from .person_deleter_controller import PersonDeleterController


class MockPeopleRepository:
    def __init__(self) -> None:
        self.delete_called_with = None

    def delete_people(self, first_name: str) -> None:
        self.delete_called_with = first_name


def test_delete():
    mock_repository = MockPeopleRepository()
    controller = PersonDeleterController(mock_repository)

    response = controller.delete("John")

    assert mock_repository.delete_called_with == "John"
    assert response["data"]["type"] == "person"
    assert response["data"]["count"] == 1
    assert response["data"]["attributes"]["first_name"] == "John"
