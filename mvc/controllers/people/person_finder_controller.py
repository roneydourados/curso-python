from typing import Dict
from models.postgres.interfaces.people_repository_interface import PeopleRepositoryInterface
from models.postgres.entities.people import PeopleTable


class PersonFinderController:
    def __init__(self, peopleRepository: PeopleRepositoryInterface) -> None:
        self.__peopleRepository = peopleRepository
        pass

    def find(self, person_id: int) -> Dict:
        person = self.__find_person_in_db(person_id)
        formated_response = self.__format_response(person)
        return formated_response

    def __find_person_in_db(self, person_id: int) -> PeopleTable:
        person = self.__peopleRepository.get_person(person_id)
        if person is None:
            raise Exception("Pessoa não encontrada")
        return person

    def __format_response(self, person: PeopleTable) -> Dict:
        return {
            "data": {
                "type": "person",
                "count": 1,
                "attributes": {
                    "first_name": person.first_name,
                    "last_name": person.last_name,
                    "pet_name": person.pet_name,
                    "pet_type": person.pet_type,
                }
            }
        }
