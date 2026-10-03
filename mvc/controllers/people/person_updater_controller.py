from typing import Dict
import re
from models.postgres.interfaces.people_repository_interface import PeopleRepositoryInterface


class PersonUpdaterController:
    def __init__(self, peopleRepository: PeopleRepositoryInterface) -> None:
        self.__peopleRepository = peopleRepository
        pass

    def update(self, person_id: int, person_info: Dict):
        first_name = person_info["first_name"]
        last_name = person_info["last_name"]
        age = person_info["age"]
        pet_id = person_info["pet_id"]

        self.__validate_first_and_last_name(first_name, last_name)
        self.__update_person(person_id, first_name, last_name, age, pet_id)
        formated_response = self.__format_response(person_id, person_info)
        return formated_response

    def __validate_first_and_last_name(self, first_name: str, last_name: str) -> None:
        #Expressão para não permitir caracteres inválido para nome
        non_valid_caracteres = re.compile(r'[^a-zA-Z\s]')

        if non_valid_caracteres.search(first_name) or non_valid_caracteres.search(last_name):
            raise ValueError("Nome e sobrenome devem conter apenas letras e espaços.")

    def __update_person(
        self, person_id: int, first_name: str, last_name: str, age: int, pet_id: int
    ) -> None:
        self.__peopleRepository.update_person(person_id, first_name, last_name, age, pet_id)

    def __format_response(self, person_id: int, person_info: Dict) -> Dict:
        return {
            "data": {
                "type": "person",
                "count": 1,
                "attributes": {
                    "id": person_id,
                    **person_info
                }
            }
        }
