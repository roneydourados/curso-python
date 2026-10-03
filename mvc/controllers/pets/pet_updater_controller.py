from typing import Dict
import re
from models.postgres.interfaces.pets_respository_interface import PetsRepositoryInterface


class PetUpdaterController:
    def __init__(self, petsRepository: PetsRepositoryInterface) -> None:
        self.__petsRepository = petsRepository
        pass

    def update(self, pet_id: int, pet_info: Dict):
        name = pet_info["name"]
        type = pet_info["type"]

        self.__validate_name(name)
        self.__update_pet(pet_id, name, type)
        formated_response = self.__format_response(pet_id, pet_info)
        return formated_response

    def __validate_name(self, name: str) -> None:
        #Expressão para não permitir caracteres inválido para nome
        non_valid_caracteres = re.compile(r'[^a-zA-Z\s]')

        if non_valid_caracteres.search(name):
            raise ValueError("Nome deve conter apenas letras e espaços.")

    def __update_pet(self, pet_id: int, name: str, type: str) -> None:
        self.__petsRepository.update_pet(pet_id, name, type)

    def __format_response(self, pet_id: int, pet_info: Dict) -> Dict:
        return {
            "data": {
                "type": "pet",
                "count": 1,
                "attributes": {
                    "id": pet_id,
                    **pet_info
                }
            }
        }
