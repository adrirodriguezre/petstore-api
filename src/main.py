import logging
from petstore_api import PetStoreAPI
from handler import PetStoreHandler
from output import OutputLogs

logging.basicConfig(level=logging.ERROR, format="%(levelname)s: %(message)s")

# 1. Crear usuario y recuperar sus datos
def section_create_and_get_user(api: PetStoreAPI, output: OutputLogs):
    output.log("\n------1. Crear usuario y recuperar sus datos------")
    user = {"id": 123, "username": "adrian", "firstName": "Test", "lastName": "Other test",
            "email": "test@test.com", "password": "123", "phone": "666555444", "userStatus": 1}
    api.create_user(user)
    output.log("Usuario creado")
    user_data = api.get_user("adrian")
    output.log(f"Datos obtenidos del usuario creado: {user_data}")

# 2. Listar nombre de mascotas vendidas
def section_list_sold_pets(api: PetStoreAPI, output: OutputLogs) -> list[dict]:
    output.log("\n------2. Listar nombre de mascotas vendidas------")
    sold_pets = api.get_pets_by_status("sold")
    output.log("Mascotas vendidas:")
    for pet in sold_pets:
        output.log(f"  id: {pet['id']}, name: {pet['name']}")
    return sold_pets

# 3. Contar nombres repetidos de mascotas
def section_count_pet_names(sold_pets: list[dict], output: OutputLogs):
    output.log("\n------3. Contar nombres repetidos de mascotas------")
    handler = PetStoreHandler(sold_pets)
    counts = handler.count_names()
    output.log("Conteo de nombres:")
    for key, value in counts.items():
        output.log(f"   {key}: {value}")

def main():
    api = PetStoreAPI()
    output = OutputLogs()

    section_create_and_get_user(api, output)
    sold_pets = section_list_sold_pets(api, output)
    section_count_pet_names(sold_pets, output)

    output.save()

if __name__ == "__main__":
    main()
