import pytest
from .person_finder_controller import PersonFinderController


class MockPerson:
    def __init__(self) -> None:
        self.first_name = "John"
        self.last_name = "Doe"
        self.pet_name = "Rex"
        self.pet_type = "dog"


class MockPeopleRepository:
    def get_person(self, person_id: int):
        return MockPerson()


class MockPeopleRepositoryNotFound:
    def get_person(self, person_id: int):
        return None


def test_find():
    controller = PersonFinderController(MockPeopleRepository())

    response = controller.find(1)

    assert response["data"]["type"] == "person"
    assert response["data"]["count"] == 1
    assert response["data"]["attributes"]["first_name"] == "John"
    assert response["data"]["attributes"]["last_name"] == "Doe"
    assert response["data"]["attributes"]["pet_name"] == "Rex"
    assert response["data"]["attributes"]["pet_type"] == "dog"


def test_find_not_found():
    controller = PersonFinderController(MockPeopleRepositoryNotFound())

    with pytest.raises(Exception) as excinfo:
        controller.find(999)

    assert str(excinfo.value) == "Pessoa não encontrada"
