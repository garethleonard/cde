import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/cde.py"


class Distribution(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.repo = self.root / "publisher"
        self.cache = self.root / "local copy"
        self.project = self.root / "personal"
        self.project.mkdir()
        self.repo.mkdir()
        for folder in ("scripts", "drafts", "releases"):
            (self.repo / folder).mkdir()
        shutil.copy(SCRIPT, self.repo / "scripts")
        (self.repo / "releases/.gitkeep").touch()
        (self.repo / "manifest.json").write_text('{"status":"unreleased"}\n')
        (self.repo / "CDE.md").write_text("# CDE — no approved release available\n")
        (self.repo / "CHANGELOG.md").touch()
        self.git("init", "-b", "main")
        self.commit()
        self.file = self.repo / "drafts/input.md"

    def git(self, *args):
        subprocess.run(["git", "-C", self.repo, *args], capture_output=True, check=True)

    def commit(self):
        self.git("add", "CDE.md", "manifest.json", "releases", "CHANGELOG.md")
        self.git("-c", "user.name=Fixture", "-c", "user.email=test@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-m", "fixture")

    def cli(self, *args, fail=False):
        script = self.repo / "scripts/cde.py" if args[0] in ("release", "validate") else SCRIPT
        result = subprocess.run([sys.executable, script, "--home", self.cache, *args],
                                capture_output=True, text=True, cwd=self.repo)
        self.assertEqual(result.returncode != 0, fail, result.stderr or result.stdout)
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr if fail else result.stdout

    def publish(self, v="1.0.0", ids="ZZ-01–03, 05", fail=False, header=None, approval=None):
        self.file.write_text(f"# Synthetic fixture\n**Version:** {header or v}\n"
                             f"**Status:** Approved\n- **{ids}:** Test only.\n")
        sha = hashlib.sha256(self.file.read_bytes()).hexdigest()
        result = self.cli("release", self.file, v, "--approver", "Fixture",
                          "--approve-sha256", approval or sha, fail=fail)
        if not fail:
            self.commit()
        return result

    def install(self):
        self.publish()
        self.cli("install", "--source", self.repo)

    def test_release_and_archive(self):
        self.cli("validate")
        self.cli("install", "--source", self.repo, fail=True)
        self.assertEqual(json.loads(self.publish())["requirement_ids"],
                         ["ZZ-01", "ZZ-02", "ZZ-03", "ZZ-05"])
        self.assertEqual(self.file.read_bytes(), (self.repo / "CDE.md").read_bytes())
        self.publish("1.1.0")
        self.cli("validate", "--base", "HEAD")
        shutil.rmtree(self.repo / "releases/1.0.0")
        self.cli("validate", "--base", "HEAD", fail=True)

    def test_gate(self):
        self.publish(approval="bad", fail=True)
        self.publish(header="2.0.0", fail=True)
        self.publish(header="1.0.0-draft", fail=True)
        for ids in ("ZZ-01, 01", "ZZ-03–01", "ZZ-00", "ZZ-X"):
            self.publish(ids=ids, fail=True)
        self.publish()
        self.publish(fail=True)
        self.publish("1.0.1", ids="ZZ-01", fail=True)

    def test_draft_isolation(self):
        self.install()
        self.file.write_text("draft")
        self.cli("sync")
        self.assertFalse((self.cache / "drafts").exists())
        self.git("add", "drafts")
        self.cli("validate", fail=True)

    def test_refresh_and_offline(self):
        self.install()
        first = json.loads(self.cli("pin"))
        self.assertEqual(first, json.loads(self.cli("install", "--source", self.repo)))
        self.publish("2.0.0")
        self.assertIn("1.0.0", self.cli("version"))
        self.assertIn("2.0.0", self.cli("pin"))
        self.assertEqual(hashlib.sha256(Path(first["path"]).read_bytes()).hexdigest(), first["sha256"])
        self.repo.rename(self.root / "gone")
        self.repo.mkdir()
        self.cli("pin", fail=True)
        self.assertIn("freshness unknown", self.cli("pin", "--offline"))

    def test_corruption(self):
        self.install()
        (self.repo / "CDE.md").write_text("bad")
        self.commit()
        self.cli("validate", fail=True)
        self.cli("sync", fail=True)
        Path(json.loads(self.cli("verify"))["path"]).write_text("bad")
        self.cli("verify", fail=True)
        self.cli("pin", "--offline", fail=True)

    def test_rollback(self):
        self.install()
        self.publish("2.0.0")
        self.cli("sync")
        self.git("branch", "prior", "HEAD~1")
        self.git("switch", "prior")
        self.git("branch", "-f", "main", "prior")
        self.cli("sync", fail=True)
        self.assertIn("2.0.0", self.cli("verify"))

    def test_client_preservation(self):
        self.install()
        for name in ("AGENTS.md", "CLAUDE.md"):
            (self.project / name).write_bytes(b"original")
        for client in ("codex", "grok-build", "claude-code"):
            args = (client, "--project", self.project)
            path = Path(self.cli("configure", *args).splitlines()[0])
            self.cli("configure", *args)
            self.cli("health", *args)
            self.assertIn(str(self.cache), path.read_text())
        path.write_bytes(b"existing")
        self.cli("configure", *args, fail=True)
        self.assertEqual(path.read_bytes(), b"existing")
        for name in ("AGENTS.md", "CLAUDE.md"):
            self.assertEqual((self.project / name).read_bytes(), b"original")

    def test_real_release_and_routes(self):
        root = SCRIPT.parents[1]
        data = (root / "releases/1.4.0/CDE.md").read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(),
                         "8fca1b857aa0fd348460034d6db5649fe473a835eeefc103824a18a6398d38a2")
        counts = dict(AGT=7, ARCH=7, CAP=3, CTR=10, CTX=11, EVAL=6, EXE=5,
                      GOV=9, IMP=4, OBS=3, SKL=7, TOOL=6, VER=11, WFL=9)
        expected = [f"{prefix}-{n:02}" for prefix, count in counts.items()
                    for n in range(1, count + 1)]
        archive = json.loads((root / "releases/1.4.0/manifest.json").read_bytes())
        self.assertEqual(archive["requirement_ids"], expected)
        import re
        for route in ["AGENTS.md", "CONTEXT.md", "README.md", "REVIEW.md",
                      *root.glob("integrations/*/README.md")]:
            path = root / route
            for target in re.findall(r"\]\(([^)#]+)", path.read_text()):
                if not target.startswith("https://"):
                    self.assertTrue((path.parent / target).exists(), target)

    def test_proposal_and_tampered_manifest(self):
        self.install()
        candidate = self.file.read_text().replace("Approved", "Proposed standard").replace("1.0.0", "1.1.0")
        self.file.write_text(candidate)
        self.cli("release", self.file, "1.1.0", "--approver", "Fixture",
                 "--approve-sha256", hashlib.sha256(self.file.read_bytes()).hexdigest(), fail=True)
        for path in [self.repo / "manifest.json", self.repo / "releases/1.0.0/manifest.json"]:
            path.write_text(path.read_text().replace("ZZ-01", "ZZ-09"))
        self.commit()
        self.cli("validate", fail=True)
        self.cli("sync", fail=True)
        self.cli("verify")

    def test_source_change_and_conflicts(self):
        self.install()
        other = self.root / "other"
        shutil.copytree(self.repo, other)
        self.cli("install", "--source", other, fail=True)
        self.cli("install", "--source", other, "--replace-source")
        self.assertEqual((self.cache / "source").read_text(), str(other.resolve()))
        (self.cache / ".sync-lock").mkdir()
        self.cli("sync", fail=True)
        self.cli("verify")
        (self.project / ".agents").symlink_to(self.repo)
        self.cli("configure", "codex", "--project", self.project, fail=True)
        self.assertFalse((self.repo / "skills").exists())

    def test_same_version_rewrite(self):
        self.install()
        for path in [self.repo / "manifest.json", self.repo / "releases/1.0.0/manifest.json"]:
            path.write_text(path.read_text().replace("Fixture", "Modified"))
        self.cli("validate", "--base", "HEAD", fail=True)
        self.commit()
        self.cli("sync", fail=True)
        self.cli("verify")
