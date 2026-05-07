from collections import Counter

class PetStoreHandler:
    def __init__(self, pets: list[dict]):
        self.pets = pets

    def count_names(self) -> dict[str, int]:
        """
        Devuelve un diccionario con el conteo de mascotas según el nombre
        """
        return dict(Counter(pet["name"] for pet in self.pets))
