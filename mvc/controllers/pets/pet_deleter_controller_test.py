from .pet_deleter_controller import PetDeleterController


class MockPetsRepository:
    def __init__(self) -> None:
        self.delete_called_with = None

    def delete_pets(self, name: str) -> None:
        self.delete_called_with = name


def test_delete():
    mock_repository = MockPetsRepository()
    controller = PetDeleterController(mock_repository)

    response = controller.delete("Rex")

    assert mock_repository.delete_called_with == "Rex"
    assert response["data"]["type"] == "pet"
    assert response["data"]["count"] == 1
    assert response["data"]["attributes"]["name"] == "Rex"
