import allure
import requests
from requests import Response


class ApiClient:

    def __init__(self):
        self._BASE_URL = "https://ips.alexgallax-edu.ru"

    @allure.step("Отправка единичного значения телеметрии для помпы {pump_id}: {payload}")
    def send_single_telemetry(self, pump_id: str, payload: dict) -> Response:
        path = f"api/v1/pumps/{pump_id}/telemetry"
        return requests.post(
            url=f"{self._BASE_URL}/{path}",
            json=payload,
        )