from typing import Dict
from models.postgres.interfaces.pets_respository_interface import PetsRepositoryInterface


class PetDeleterController:
    def __init__(self, petsRepository: PetsRepositoryInterface) -> None:
        self.__petsRepository = petsRepository
        pass

    def delete(self, name: str) -> Dict:
        self.__delete_pet(name)
        formated_response = self.__format_response(name)
        return formated_response

    def __delete_pet(self, name: str) -> None:
        self.__petsRepository.delete_pets(name)

    def __format_response(self, name: str) -> Dict:
        return {
            "data": {
                "type": "pet",
                "count": 1,
                "attributes": {
                    "name": name
                }
            }
        }
