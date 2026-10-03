import pytest
from .person_creator_controller import PersonCreatorController


class MockPeopleRepository:
    def create_person(self, first_name: str, last_name: str, age: int, pet_id: int) -> None:
        pass


def test_create():
    person_info = {
        "first_name": "John",
        "last_name": "Doe",
        "age": 30,
        "pet_id": 1,
    }
    controller = PersonCreatorController(MockPeopleRepository())

    response = controller.create(person_info)

    assert response["data"]["type"] == "person"
    assert response["data"]["count"] == 1
    assert response["data"]["attributes"] == person_info


def test_create_error():
    person_info = {
        "first_name": "John123",
        "last_name": "Doe",
        "age": 30,
        "pet_id": 1,
    }
    controller = PersonCreatorController(MockPeopleRepository())

    with pytest.raises(ValueError) as excinfo:
        controller.create(person_info)

    assert str(excinfo.value) == "Nome e sobrenome devem conter apenas letras e espaços."
