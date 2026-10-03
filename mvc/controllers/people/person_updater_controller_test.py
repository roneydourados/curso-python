import pytest
from .person_updater_controller import PersonUpdaterController


class MockPeopleRepository:
    def update_person(
        self, person_id: int, first_name: str, last_name: str, age: int, pet_id: int
    ) -> None:
        pass


def test_update():
    person_id = 1
    person_info = {
        "first_name": "Johnny",
        "last_name": "Doe",
        "age": 31,
        "pet_id": 2,
    }
    controller = PersonUpdaterController(MockPeopleRepository())

    response = controller.update(person_id, person_info)

    assert response["data"]["type"] == "person"
    assert response["data"]["count"] == 1
    assert response["data"]["attributes"]["id"] == person_id
    assert response["data"]["attributes"]["first_name"] == "Johnny"
    assert response["data"]["attributes"]["last_name"] == "Doe"
    assert response["data"]["attributes"]["age"] == 31
    assert response["data"]["attributes"]["pet_id"] == 2


def test_update_error():
    person_info = {
        "first_name": "Johnny@",
        "last_name": "Doe",
        "age": 31,
        "pet_id": 2,
    }
    controller = PersonUpdaterController(MockPeopleRepository())

    with pytest.raises(ValueError) as excinfo:
        controller.update(1, person_info)

    assert str(excinfo.value) == "Nome e sobrenome devem conter apenas letras e espaços."
