from typing import Dict
from models.postgres.interfaces.people_repository_interface import PeopleRepositoryInterface


class PersonDeleterController:
    def __init__(self, peopleRepository: PeopleRepositoryInterface) -> None:
        self.__peopleRepository = peopleRepository
        pass

    def delete(self, first_name: str) -> Dict:
        self.__delete_person(first_name)
        formated_response = self.__format_response(first_name)
        return formated_response

    def __delete_person(self, first_name: str) -> None:
        self.__peopleRepository.delete_people(first_name)

    def __format_response(self, first_name: str) -> Dict:
        return {
            "data": {
                "type": "person",
                "count": 1,
                "attributes": {
                    "first_name": first_name
                }
            }
        }
