import pytest
from .pet_creator_controller import PetCreatorController


class MockPetsRepository:
    def create_pet(self, name: str, type: str) -> None:
        pass


def test_create():
    pet_info = {
        "name": "Rex",
        "type": "dog",
    }
    controller = PetCreatorController(MockPetsRepository())

    response = controller.create(pet_info)

    assert response["data"]["type"] == "pet"
    assert response["data"]["count"] == 1
    assert response["data"]["attributes"] == pet_info


def test_create_error():
    pet_info = {
        "name": "Rex123",
        "type": "dog",
    }
    controller = PetCreatorController(MockPetsRepository())

    with pytest.raises(ValueError) as excinfo:
        controller.create(pet_info)

    assert str(excinfo.value) == "Nome deve conter apenas letras e espaços."
