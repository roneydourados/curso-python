from src.controllers.ia.ia_programmer_controller import IaProgrammerController
from src.ia.drivers.gemini import Gemini
from src.views.ia.ia_programmer_view import IaProgrammerView


def ia_programmer_composer() -> IaProgrammerView:
    driver = Gemini()
    controller = IaProgrammerController(driver)
    view = IaProgrammerView(controller)
    return view
