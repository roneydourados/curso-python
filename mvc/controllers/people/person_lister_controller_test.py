from models.postgres.entities.people import PeopleTable
from .person_lister_controller import PersonListerController


class MockPeopleRepository:
    def get_all_people(self):
        return [
            PeopleTable(
                id=1,
                first_name="John",
                last_name="Doe",
                age=30,
                pet_id=1,
            ),
            PeopleTable(
                id=2,
                first_name="Jane",
                last_name="Doe",
                age=25,
                pet_id=2,
            ),
        ]


class MockPeopleRepositoryEmpty:
    def get_all_people(self):
        return []


def test_list():
    controller = PersonListerController(MockPeopleRepository())

    response = controller.list()

    assert response["data"]["type"] == "person"
    assert response["data"]["count"] == 2
    assert response["data"]["attributes"][0]["first_name"] == "John"
    assert response["data"]["attributes"][1]["first_name"] == "Jane"
    assert response["data"]["attributes"][0]["id"] == 1
    assert response["data"]["attributes"][1]["pet_id"] == 2


def test_list_empty():
    controller = PersonListerController(MockPeopleRepositoryEmpty())

    response = controller.list()

    assert response["data"]["type"] == "person"
    assert response["data"]["count"] == 0
    assert response["data"]["attributes"] == []
