import pytest
from .pet_updater_controller import PetUpdaterController


class MockPetsRepository:
    def update_pet(self, pet_id: int, name: str, type: str) -> None:
        pass


def test_update():
    pet_id = 1
    pet_info = {
        "name": "Jorgin",
        "type": "hamster",
    }
    controller = PetUpdaterController(MockPetsRepository())

    response = controller.update(pet_id, pet_info)

    assert response["data"]["type"] == "pet"
    assert response["data"]["count"] == 1
    assert response["data"]["attributes"]["id"] == pet_id
    assert response["data"]["attributes"]["name"] == "Jorgin"
    assert response["data"]["attributes"]["type"] == "hamster"


def test_update_error():
    pet_info = {
        "name": "Jorgin@",
        "type": "hamster",
    }
    controller = PetUpdaterController(MockPetsRepository())

    with pytest.raises(ValueError) as excinfo:
        controller.update(1, pet_info)

    assert str(excinfo.value) == "Nome deve conter apenas letras e espaços."
