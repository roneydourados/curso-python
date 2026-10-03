from typing import Dict, List
from models.postgres.interfaces.pets_respository_interface import PetsRepositoryInterface
from models.postgres.entities.pets import PetsTable


class PetListerController:
    def __init__(self, petsRepository: PetsRepositoryInterface) -> None:
        self.__petsRepository = petsRepository
        pass

    def list(self) -> Dict:
        pets = self.__get_all_pets()
        formated_response = self.__format_response(pets)
        return formated_response

    def __get_all_pets(self) -> List:
        pets = self.__petsRepository.get_all_pets()
        return pets

    def __format_response(self, pets: List[PetsTable]) -> Dict:
        pets_attributes = []
        for pet in pets:
            pets_attributes.append({
                "id": pet.id,
                "name": pet.name,
                "type": pet.type,
            })

        return {
            "data": {
                "type": "pet",
                "count": len(pets_attributes),
                "attributes": pets_attributes
            }
        }
