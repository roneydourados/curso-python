from typing import Dict, List
from models.postgres.interfaces.people_repository_interface import PeopleRepositoryInterface
from models.postgres.entities.people import PeopleTable


class PersonListerController:
    def __init__(self, peopleRepository: PeopleRepositoryInterface) -> None:
        self.__peopleRepository = peopleRepository
        pass

    def list(self) -> Dict:
        people = self.__get_all_people()
        formated_response = self.__format_response(people)
        return formated_response

    def __get_all_people(self) -> List:
        people = self.__peopleRepository.get_all_people()
        return people

    def __format_response(self, people: List[PeopleTable]) -> Dict:
        people_attributes = []
        for person in people:
            people_attributes.append({
                "id": person.id,
                "first_name": person.first_name,
                "last_name": person.last_name,
                "age": person.age,
                "pet_id": person.pet_id,
            })

        return {
            "data": {
                "type": "person",
                "count": len(people_attributes),
                "attributes": people_attributes
            }
        }
