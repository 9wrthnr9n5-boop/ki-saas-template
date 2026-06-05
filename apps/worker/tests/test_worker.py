import os
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from app.main import DEFAULT_INTERVAL_SECONDS, read_interval  # noqa: E402


class WorkerConfigTest(unittest.TestCase):
    def tearDown(self) -> None:
        os.environ.pop("WORKER_INTERVAL_SECONDS", None)

    def test_default_interval(self) -> None:
        os.environ.pop("WORKER_INTERVAL_SECONDS", None)

        self.assertEqual(read_interval(), DEFAULT_INTERVAL_SECONDS)

    def test_invalid_interval_falls_back_to_default(self) -> None:
        os.environ["WORKER_INTERVAL_SECONDS"] = "invalid"

        self.assertEqual(read_interval(), DEFAULT_INTERVAL_SECONDS)

    def test_minimum_interval_is_one_second(self) -> None:
        os.environ["WORKER_INTERVAL_SECONDS"] = "0.1"

        self.assertEqual(read_interval(), 1.0)


if __name__ == "__main__":
    unittest.main()
