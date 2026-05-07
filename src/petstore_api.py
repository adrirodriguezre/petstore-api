import requests
import logging

logger = logging.getLogger(__name__)

class PetStoreAPI:
    BASE_URL = "https://petstore.swagger.io/v2"

    def create_user(self, user: dict) -> dict:
        """
        Crear usuario
        """
        try:
            response = requests.post(f"{self.BASE_URL}/user", json=user)
            response.raise_for_status()
            return response.json() if response.content else None
        except requests.exceptions.HTTPError as e:
            logger.error(f"Error al crear el usuario '{user['username']}': {e}")
            raise
        except requests.exceptions.ConnectionError:
            logger.error("No se pudo conectar con la API")
            raise

    def get_user(self, username: str) -> dict:
        """
        Obtener datos del usuario por username
        """
        try:
            response = requests.get(f"{self.BASE_URL}/user/{username}")
            response.raise_for_status()
            return response.json()
        except requests.exceptions.HTTPError as e:
            logger.error(f"Error al obtener usuario {username}: {e}")
            raise
        except requests.exceptions.ConnectionError:
            logger.error("No se pudo conectar con la API")
            raise

    def get_pets_by_status(self, status: str) -> list[dict]:
        """
        Obtener mascotas filtradas por estado
        """
        try:
            response = requests.get(f"{self.BASE_URL}/pet/findByStatus", params={"status": status})
            response.raise_for_status()
            return self._parse_pet_names(response.json())
        except requests.exceptions.HTTPError as e:
            logger.error(f"Error al obtener mascotas con status '{status}': {e}")
            raise
        except requests.exceptions.ConnectionError:
            logger.error("No se pudo conectar con la API")
            raise

    def _parse_pet_names(self, pets: list) -> list[dict]:
        """
        Filtrar mascotas que tienen el campo 'name'
        """
        return [
            {"id": pet["id"], "name": pet["name"]}
            for pet in pets
            if "name" in pet
        ]
