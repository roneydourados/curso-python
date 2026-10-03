from models.postgres.entities.pets import PetsTable
from .pet_lister_controller import PetListerController


class MockPetsRepository:
    def get_all_pets(self):
        return [
            PetsTable(id=1, name="Rex", type="dog"),
            PetsTable(id=2, name="Mimi", type="cat"),
        ]


class MockPetsRepositoryEmpty:
    def get_all_pets(self):
        return []


def test_list():
    controller = PetListerController(MockPetsRepository())

    response = controller.list()

    assert response["data"]["type"] == "pet"
    assert response["data"]["count"] == 2
    assert response["data"]["attributes"][0]["name"] == "Rex"
    assert response["data"]["attributes"][1]["name"] == "Mimi"
    assert response["data"]["attributes"][0]["id"] == 1
    assert response["data"]["attributes"][1]["type"] == "cat"


def test_list_empty():
    controller = PetListerController(MockPetsRepositoryEmpty())

    response = controller.list()

    assert response["data"]["type"] == "pet"
    assert response["data"]["count"] == 0
    assert response["data"]["attributes"] == []
