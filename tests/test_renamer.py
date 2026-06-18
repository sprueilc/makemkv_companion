import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from makemkv_companion import renamer


class TestRenamer(unittest.TestCase):
    def test_rename_files_moves_selected_video_and_extras(self):
        with tempfile.TemporaryDirectory() as tmpdir:
            Path(tmpdir, "movie1.mkv").write_text("x")
            Path(tmpdir, "movie2.mp4").write_text("y")
            Path(tmpdir, "notes.txt").write_text("z")

            mock_select = patch("makemkv_companion.renamer.questionary.select").start()
            try:
                mock_select.return_value.ask.return_value = "movie1.mkv - 0.00 MB"
                renamer.rename_files(
                    tmpdir,
                    {"title": "Example Movie", "release_date": "2025-08-01"},
                )
            finally:
                patch.stopall()

            renamed = Path(tmpdir, "Example Movie (2025).mkv")
            extras = Path(tmpdir, "extras")
            self.assertTrue(renamed.exists())
            self.assertTrue(extras.is_dir())
            self.assertTrue((extras / "movie2.mp4").exists())
            self.assertTrue((extras / "notes.txt").exists())


if __name__ == "__main__":
    unittest.main()
