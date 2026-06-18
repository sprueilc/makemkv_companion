import unittest
from unittest.mock import patch

from makemkv_companion import makemkv_out


class TestMakeMKVOut(unittest.TestCase):
    @patch("makemkv_companion.makemkv_out.os.walk")
    @patch("makemkv_companion.makemkv_out.questionary.select")
    def test_makemkv_select_returns_directory(self, mock_select, mock_walk):
        mock_walk.return_value = [("/tmp", ["DISC1", "DISC2"], [])]
        mock_select.return_value.ask.return_value = "DISC1"

        result = makemkv_out.makemkv_select("/tmp")

        self.assertEqual(result, "DISC1")
        mock_select.assert_called_once()

    @patch("makemkv_companion.makemkv_out.dotenv_values", return_value={"MAKEMKV_OUT_PATH": "/tmp/out"})
    def test_makemkv_directory_reads_env_path(self, mock_dotenv):
        result = makemkv_out.makemkv_directory()

        self.assertEqual(result, "/tmp/out")
        mock_dotenv.assert_called_once()


if __name__ == "__main__":
    unittest.main()
