#!/usr/bin/env python3
import importlib.util
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch
spec=importlib.util.spec_from_file_location("skills",Path(__file__).with_name("import-skills.py"))
skills=importlib.util.module_from_spec(spec); spec.loader.exec_module(skills)
class ImportTests(unittest.TestCase):
    def test_stage_activate_tamper_and_skip(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)/"lab"; root.mkdir(); repo=Path(t)/"repo"; repo.mkdir()
            subprocess.run(["git","init","-q",str(repo)],check=True)
            folder=repo/"skills"/"demo"; folder.mkdir(parents=True)
            (folder/"SKILL.md").write_text("---\nname: demo\ndescription: sample\n---\n")
            (folder/"test.py").write_text("raise RuntimeError('Never executed')\n")
            subprocess.run(["git","-C",str(repo),"add","."],check=True)
            subprocess.run(["git","-C",str(repo),"-c","user.name=Test","-c","user.email=test@example.invalid","commit","-qm","fixture"],check=True)
            review=root/"skill-review"; review.mkdir()
            entry={"name":"demo","repo":"test/demo","path":"skills/demo","note":"test"}
            skills.state(repo,review,entry)
            record=json.loads((review/"demo.json").read_text())
            self.assertEqual(record["sha256"],skills.digest(review/"demo"))
            with patch("sys.stdin.isatty",return_value=False):
                skills.activate(root,[entry])
            self.assertFalse((root/".agents"/"skills"/"demo").exists())
            with patch("sys.stdin.isatty",return_value=True),patch("builtins.input",return_value="APPROVE"):
                skills.activate(root,[entry])
            dst=root/".agents"/"skills"/"demo"
            self.assertEqual(skills.digest(dst),record["sha256"])
            (dst/"SKILL.md").write_text("custom")
            with patch("sys.stdin.isatty",return_value=True),patch("builtins.input",return_value="APPROVE"):
                skills.activate(root,[entry])
            self.assertEqual((dst/"SKILL.md").read_text(),"custom")
            (review/"demo"/"SKILL.md").write_text("tampered")
            with self.assertRaises(ValueError): skills.state(repo,review,entry)
    def test_reject_archive_traversal_and_symlink(self):
        with tempfile.TemporaryDirectory() as t:
            t=Path(t); dest=t/"out"; dest.mkdir(); archive=t/"bad.tar"
            for name,link in [("../outside",False),("skills/demo/link",True)]:
                with tarfile.open(archive,"w") as tf:
                    m=tarfile.TarInfo(name)
                    if link: m.type=tarfile.SYMTYPE; m.linkname="/etc/passwd"; tf.addfile(m)
                    else: m.size=1; tf.addfile(m,io.BytesIO(b"x"))
                with self.assertRaises(ValueError): skills.extract_archive(archive,dest,"skills/demo")
    def test_client_destinations_and_separate_approval(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t); review=root/"skill-review"; review.mkdir()
            entry={"name":"demo","repo":"test/demo","path":"skills/demo","note":"test"}
            src=review/"demo"; src.mkdir(); (src/"SKILL.md").write_text("---\nname: demo\ndescription: demo\n---\n")
            (review/"demo.json").write_text(json.dumps({**entry,"commit":"0"*40,"sha256":skills.digest(src)}))
            with patch("sys.stdin.isatty",return_value=True),patch("builtins.input",side_effect=["SKIP","APPROVE"]):
                skills.activate(root,[entry],"both")
            self.assertFalse((root/".agents/skills/demo").exists())
            target=root/".claude/skills/demo"
            self.assertEqual(skills.digest(target),skills.digest(src))
            target.joinpath("SKILL.md").write_text("custom")
            with patch("sys.stdin.isatty",return_value=True),patch("builtins.input",side_effect=AssertionError):
                skills.activate(root,[entry],"claude")
                skills.activate(root,[entry],"none")
            self.assertEqual(target.joinpath("SKILL.md").read_text(),"custom")
    def test_claude_policy_preserves_existing(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t); (root/"CLAUDE.md").write_text("existing\n")
            cmd=[sys.executable,str(Path(__file__).with_name("import-skills.py")),"policy","--root",t,"--agent","claude"]
            subprocess.run(cmd,check=True); subprocess.run(cmd,check=True)
            data=(root/"CLAUDE.md").read_text()
            self.assertTrue(data.startswith("existing\n"))
            self.assertEqual(data.count("<!-- re-lab-claude-policy -->"),1)
    def test_reference_only_never_activated(self):
        with tempfile.TemporaryDirectory() as t:
            root=Path(t)
            with patch("sys.stdin.isatty",return_value=True),patch("builtins.input",side_effect=AssertionError):
                skills.activate(root,[{"name":"ref","repo":"x/y","path":"skill","note":"ref","reference_only":True}])
            self.assertFalse((root/".agents/skills/ref").exists())
if __name__=="__main__": unittest.main()
