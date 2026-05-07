import pytest
from unittest.mock import patch, MagicMock
from src.petstore_api import PetStoreAPI

class TestPetStoreAPI:

    def setup_method(self):
        self.api = PetStoreAPI()

    @patch("src.petstore_api.requests.post")
    def test_create_user_ok(self, mock_post):
        mock_post.return_value = MagicMock(status_code=200, content=True)
        mock_post.return_value.json.return_value = {"code": 200, "message": "123"}

        user = {"id": 123, "username": "adrian"}
        result = self.api.create_user(user)

        mock_post.assert_called_once()
        assert result["code"] == 200

    @patch("src.petstore_api.requests.get")
    def test_get_user_ok(self, mock_get):
        mock_get.return_value = MagicMock(status_code=200)
        mock_get.return_value.json.return_value = {"id": 123, "username": "adrian"}

        result = self.api.get_user("adrian")

        assert result["username"] == "adrian"
        assert result["id"] == 123

    @patch("src.petstore_api.requests.get")
    def test_get_user_not_found_raises_exception(self, mock_get):
        mock_get.return_value = MagicMock(status_code=404)
        mock_get.return_value.raise_for_status.side_effect = Exception("404 Not Found")

        with pytest.raises(Exception):
            self.api.get_user("usuario_inexistente")

    @patch("src.petstore_api.requests.get")
    def test_get_pets_by_status_returns_only_pets_with_name(self, mock_get):
        mock_get.return_value = MagicMock(status_code=200)
        mock_get.return_value.json.return_value = [
            {"id": 1, "name": "Luna"},
            {"id": 2, "name": "Max"},
            {"id": 3}
        ]

        result = self.api.get_pets_by_status("sold")

        assert len(result) == 2
        assert all("name" in pet for pet in result)

    @patch("src.petstore_api.requests.get")
    def test_get_pets_by_status_returns_correct_format(self, mock_get):
        mock_get.return_value = MagicMock(status_code=200)
        mock_get.return_value.json.return_value = [
            {"id": 1, "name": "Luna", "status": "sold", "photoUrls": []}
        ]

        result = self.api.get_pets_by_status("sold")

        assert result[0] == {"id": 1, "name": "Luna"}
        assert "status" not in result[0]
