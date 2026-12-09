import datetime as dt
import os
import pathlib
import sys
import tempfile
import time
import unittest
from unittest.mock import patch
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "scripts"))
from runner_cleanup import job_dir, sweep, remove
from prune_runs import prune_candidates

class MaintenanceTests(unittest.TestCase):
    def test_sweep_only_old_owned_paths(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            old = root / "lik-ci-123-1-armv7-smoke"
            new = root / "lik-ci-124-1-mac-native"
            unrelated = root / "other-project"
            for p in [old, new, unrelated]:
                p.mkdir()
            past = time.time() - 90000
            for p in [old, unrelated]:
                os.utime(p, (past, past))
            sweep(root)
            self.assertFalse(old.exists())
            self.assertTrue(new.exists())
            self.assertTrue(unrelated.exists())

    def test_path_guard_and_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = pathlib.Path(tmp).resolve()
            outside = root / "other"
            outside.mkdir()
            link = root / "lik-ci-1-1-mac-native"
            link.symlink_to(outside, target_is_directory=True)
            with patch.dict(os.environ, {"LIK_JOB_DIR": str(link)}):
                remove(job_dir(root))
            self.assertTrue(outside.exists())
            self.assertFalse(link.is_symlink())
            with patch.dict(os.environ, {"LIK_JOB_DIR": str(outside)}):
                with self.assertRaises(SystemExit):
                    job_dir(root)

    def test_pruning(self):
        now = dt.datetime(2026, 12, 9, tzinfo=dt.timezone.utc)
        def run(id, days, conclusion, status="completed"):
            stamp = (now - dt.timedelta(days=days)).isoformat()
            return dict(id=id, created_at=stamp, updated_at=stamp, conclusion=conclusion,
                        status=status, head_branch="main", event="push")
        runs = [run(1, 40, "success"), run(2, 35, "success"), run(3, 9, "cancelled"),
                run(4, 10, "failure"), run(5, 50, None, "in_progress"), run(6, 40, "failure"),
                run(7, 40, "failure")]
        self.assertEqual(set(prune_candidates(runs, now, 7)), {1, 3, 6})
