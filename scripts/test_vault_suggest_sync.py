#!/usr/bin/env python3
"""Tests for the git sync step of .claude/hooks/vault-suggest.{ps1,sh}.
Run: python3 -m unittest discover -s scripts -p 'test_*.py' -v

Each test builds a throwaway remote + vault clone and runs the hook against it (VAULT_DIR), so the real vault
and GitHub are never touched. The .ps1 runs where PowerShell exists; the .sh runs where a non-WSL bash exists.
"""
import json
import os
import shutil
import subprocess
import tempfile
import time
import unittest
from pathlib import Path

HOOKS = Path(__file__).resolve().parent.parent / ".claude" / "hooks"


def _bash():
    if os.name == "nt":  # C:\Windows\System32\bash.exe is WSL and cannot see these temp paths
        p = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "Git" / "bin" / "bash.exe"
        return str(p) if p.exists() else None
    return shutil.which("bash")


RUNNERS = {
    "ps1": (lambda h: [shutil.which("powershell") or shutil.which("pwsh"), "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", str(h)])
    if (shutil.which("powershell") or shutil.which("pwsh")) else None,
    "sh": (lambda h: [_bash(), str(h)]) if _bash() else None,
}


def git(cwd, *args):
    return subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True, check=True).stdout.strip()


class SyncTests:
    ext = None

    def setUp(self):
        if not RUNNERS[self.ext]:
            self.skipTest(f"no shell for .{self.ext}")
        self.tmp = Path(tempfile.mkdtemp())
        self.remote, self.seed, self.vault, self.empty = (self.tmp / n for n in ("remote.git", "seed", "vault", "empty"))
        self.empty.mkdir()
        hookdir = self.tmp / "h" / "hooks"  # outside any vault, so the hook falls back to VAULT_DIR
        hookdir.mkdir(parents=True)
        self.hook = hookdir / f"vault-suggest.{self.ext}"
        shutil.copy(HOOKS / self.hook.name, self.hook)
        subprocess.run(["git", "init", "-q", "--bare", "-b", "main", str(self.remote)], check=True)
        subprocess.run(["git", "clone", "-q", str(self.remote), str(self.seed)], check=True)
        for repo in (self.seed,):
            git(repo, "config", "user.email", "t@t"); git(repo, "config", "user.name", "t")
        (self.seed / "wiki").mkdir()
        (self.seed / "wiki" / "index.md").write_text("| slug | type | title |\n", encoding="utf-8")
        git(self.seed, "add", "-A"); git(self.seed, "commit", "-q", "-m", "init"); git(self.seed, "push", "-q", "origin", "HEAD:main")
        subprocess.run(["git", "clone", "-q", str(self.remote), str(self.vault)], check=True)
        git(self.vault, "config", "user.email", "t@t"); git(self.vault, "config", "user.name", "t")

    def tearDown(self):
        if hasattr(self, "tmp"):
            shutil.rmtree(self.tmp, ignore_errors=True)

    def advance_remote(self, name="new.md"):
        (self.seed / name).write_text("x\n", encoding="utf-8")
        git(self.seed, "add", "-A"); git(self.seed, "commit", "-q", "-m", name); git(self.seed, "push", "-q", "origin", "HEAD:main")
        return git(self.seed, "rev-parse", "HEAD")

    def run_hook(self):
        env = dict(os.environ, VAULT_DIR=str(self.vault))
        r = subprocess.run(RUNNERS[self.ext](self.hook), input=json.dumps({"cwd": str(self.empty)}),
                           capture_output=True, text=True, encoding="utf-8", errors="replace", env=env, timeout=90)
        self.assertEqual(r.returncode, 0, r.stderr)
        if r.stdout.strip():
            json.loads(r.stdout)  # the host drops output that is not valid JSON
        return r.stdout

    def old(self, *args):
        """Run git in the vault with a reflog time two days back, so the branch looks idle."""
        env = dict(os.environ, GIT_COMMITTER_DATE=f"@{int(time.time()) - 2 * 86400} +0000")
        subprocess.run(["git", "-C", str(self.vault), *args], capture_output=True, check=True, env=env)

    def commit_file(self, repo, name, text="w\n", idle=False):
        (repo / name).write_text(text, encoding="utf-8")
        git(repo, "add", "-A")
        (self.old if idle else (lambda *a: git(repo, *a)))("commit", "-q", "-m", name)

    def test_idle_merged_branch_switches_to_main(self):
        self.old("checkout", "-q", "-b", "feature")
        tip = self.advance_remote()
        out = self.run_hook()
        self.assertEqual(git(self.vault, "branch", "--show-current"), "main")
        self.assertEqual(git(self.vault, "rev-parse", "HEAD"), tip)
        self.assertIn("switched back to main", out)

    def test_idle_rebase_merged_branch_switches_to_main(self):
        # PRs land with `gh pr merge --rebase`, so a merged branch is not an ancestor of main, only patch-equal
        self.old("checkout", "-q", "-b", "feature")
        self.commit_file(self.vault, "work.md", idle=True)
        self.commit_file(self.seed, "work.md"); git(self.seed, "push", "-q", "origin", "HEAD:main")
        self.run_hook()
        self.assertEqual(git(self.vault, "branch", "--show-current"), "main")

    def test_branch_ahead_of_stale_upstream_does_not_get_stuck(self):
        # 2026-12-18: the local branch sat on main's tip while its upstream was 57 commits older; a plain
        # `git pull --rebase` replayed main onto that upstream and stopped mid-rebase on a conflict.
        git(self.vault, "checkout", "-q", "-b", "feature"); git(self.vault, "push", "-q", "-u", "origin", "feature")
        tip = self.advance_remote()
        git(self.vault, "fetch", "-q"); self.old("reset", "-q", "--hard", "origin/main")
        self.run_hook()
        self.assertFalse((self.vault / ".git" / "rebase-merge").exists())
        self.assertEqual(git(self.vault, "branch", "--show-current"), "main")
        self.assertEqual(git(self.vault, "rev-parse", "HEAD"), tip)

    def test_fresh_branch_is_left_alone(self):
        # a session that just ran `git checkout -b` has no commit yet; switching it would put its first commit on main
        git(self.vault, "checkout", "-q", "-b", "feature")
        self.advance_remote()
        out = self.run_hook()
        self.assertEqual(git(self.vault, "branch", "--show-current"), "feature")
        self.assertIn("used in the last 24 hours", out)
        self.assertIn("1 commits behind origin/main", out)

    def test_idle_unmerged_branch_stays_and_warns(self):
        self.old("checkout", "-q", "-b", "feature")
        self.commit_file(self.vault, "work.md", idle=True)
        self.advance_remote()
        out = self.run_hook()
        self.assertEqual(git(self.vault, "branch", "--show-current"), "feature")
        self.assertIn("commits that are not on main", out)

    def test_dirty_branch_stays_and_warns(self):
        self.old("checkout", "-q", "-b", "feature")
        (self.vault / "wiki" / "index.md").write_text("edited\n", encoding="utf-8")
        self.advance_remote()
        out = self.run_hook()
        self.assertEqual(git(self.vault, "branch", "--show-current"), "feature")
        self.assertIn("uncommitted changes", out)

    def test_operation_in_progress_is_left_alone(self):
        head = git(self.vault, "rev-parse", "HEAD")
        (self.vault / ".git" / "MERGE_HEAD").write_text(head + "\n", encoding="utf-8")
        self.advance_remote()
        out = self.run_hook()
        self.assertEqual(git(self.vault, "rev-parse", "HEAD"), head)
        self.assertTrue((self.vault / ".git" / "MERGE_HEAD").exists())
        self.assertIn("in progress", out)

    def test_main_catches_up_silently(self):
        tip = self.advance_remote()
        out = self.run_hook()
        self.assertEqual(git(self.vault, "rev-parse", "HEAD"), tip)
        self.assertEqual(out.strip(), "")

    def test_main_with_unsaved_edits_keeps_them(self):
        (self.vault / "draft.md").write_text("mine\n", encoding="utf-8")
        tip = self.advance_remote()
        self.run_hook()
        self.assertEqual(git(self.vault, "rev-parse", "HEAD"), tip)
        self.assertEqual((self.vault / "draft.md").read_text(encoding="utf-8"), "mine\n")
        self.assertEqual(git(self.vault, "stash", "list"), "")

    def test_diverged_main_is_left_alone_and_warned(self):
        self.commit_file(self.vault, "wiki/index.md", "local\n")
        local = git(self.vault, "rev-parse", "HEAD")
        self.commit_file(self.seed, "wiki/index.md", "remote\n"); git(self.seed, "push", "-q", "origin", "HEAD:main")
        out = self.run_hook()
        self.assertEqual(git(self.vault, "rev-parse", "HEAD"), local)
        self.assertFalse((self.vault / ".git" / "rebase-merge").exists())
        self.assertIn("could not be fast-forwarded", out)

    def test_unreachable_remote_warns(self):
        git(self.vault, "remote", "set-url", "origin", str(self.tmp / "missing.git"))
        out = self.run_hook()
        self.assertIn("could not fetch", out)


class Ps1SyncTests(SyncTests, unittest.TestCase):
    ext = "ps1"


class ShSyncTests(SyncTests, unittest.TestCase):
    ext = "sh"


if __name__ == "__main__":
    unittest.main()
