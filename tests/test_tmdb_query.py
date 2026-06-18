import unittest
from unittest.mock import MagicMock, patch

from makemkv_companion import tmdb_query


class TestTMDbQuery(unittest.TestCase):
    @patch("makemkv_companion.tmdb_query.tmdb_api_key")
    @patch("makemkv_companion.tmdb_query.dotenv_values", return_value={"TMDB_API_KEY": "test-key"})
    @patch("makemkv_companion.tmdb_query.tmdb_authenticate")
    @patch("makemkv_companion.tmdb_query.tmdb")
    def test_tmdb_query_returns_first_result(
        self,
        mock_tmdb_module,
        mock_authenticate,
        mock_dotenv,
        mock_api_key,
    ):
        search_instance = MagicMock()
        search_instance.movie.return_value = {
            "results": [
                {"id": 1, "title": "Example Movie", "release_date": "2025-08-01"}
            ]
        }
        mock_tmdb_module.Search.return_value = search_instance

        result = tmdb_query.tmdb_query("Example Movie")

        self.assertEqual(result["title"], "Example Movie")
        mock_authenticate.assert_called_once_with(
            "test-key",
            "https://api.themoviedb.org/3/search",
            {"accept": "application/json"},
        )
        self.assertEqual(mock_tmdb_module.API_KEY, "test-key")


if __name__ == "__main__":
    unittest.main()
