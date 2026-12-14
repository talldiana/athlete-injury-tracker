import pytest
from unittest.mock import patch, MagicMock
from tracker.wger_service import fetch_exercises_by_body_part


class TestWgerService: #connection error, returns list
    @patch('tracker.wger_service.requests.get')
    def test_fetch_exercises_connection_error(self, mock_get):
        import requests
        mock_get.side_effect = requests.exceptions.ConnectionError

        result = fetch_exercises_by_body_part("Legs")
        assert result == []  #should return empty list not crash