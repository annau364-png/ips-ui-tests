import allure
import pytest
from playwright.sync_api import expect

from web_practice.api.api_client import ApiClient
from web_practice.data.expected import (
    GLUCOSE_LEVEL_HIGH,
    GLUCOSE_LEVEL_LOW,
    GLUCOSE_LEVEL_NORMAL,
)
from web_practice.data.generators import (
    boundary_high_glucose,
    boundary_low_glucose,
    high_glucose_value,
    low_glucose_value,
    normal_glucose_value,
    telemetry_payload,
)
from web_practice.pages.dashboard_page import DashboardPage
from web_practice.utils.round_digit import round_glucose_value_as_dashboard


@allure.suite("UI-тесты симулятора инфузионной помпы")
@allure.sub_suite("Dashboard")
class TestDashboard:

    @allure.title("Отображение значения глюкозы {glucose} и подписи уровня")
    @allure.description("Проверка значения глюкозы и подписи уровня на dashboard, включая граничные значения.")
    @pytest.mark.parametrize(
        "glucose, expected_level",
        [
            (normal_glucose_value(), GLUCOSE_LEVEL_NORMAL),
            (low_glucose_value(), GLUCOSE_LEVEL_LOW),
            (high_glucose_value(), GLUCOSE_LEVEL_HIGH),
            (boundary_low_glucose(), GLUCOSE_LEVEL_LOW),
            (boundary_high_glucose(), GLUCOSE_LEVEL_HIGH),
        ],
        ids=["normal", "low", "high", "boundary_min", "boundary_max"],
    )
    def test_glucose_value_and_level_display(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
        glucose: float,
        expected_level: str,
    ):
        api_client.send_single_telemetry(pump_id, telemetry_payload(glucose))

        (
            dashboard_page
            .open()
            .fill_pump_input(pump_id)
            .click_pump_button()
        )

        with allure.step("Проверить отображение значения глюкозы"):
            expect(dashboard_page.glucose_value).to_have_text(
                round_glucose_value_as_dashboard(glucose)
            )

        with allure.step("Проверить подпись уровня глюкозы"):
            expect(dashboard_page.glucose_level).to_have_text(expected_level)

    @allure.title("Счётчик тревог увеличивается на 1 при глюкозе {glucose}")
    @allure.description("Проверка увеличения счётчика тревог на 1 при низком и высоком значении глюкозы.")
    @pytest.mark.parametrize(
        "glucose",
        [low_glucose_value(), high_glucose_value()],
        ids=["low", "high"],
    )
    def test_alerts_counter_increases_by_one(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
        glucose: float,
    ):
        (
            dashboard_page
            .open()
            .fill_pump_input(pump_id)
            .click_pump_button()
        )

        initial_count = dashboard_page.get_alerts_counter()

        api_client.send_single_telemetry(pump_id, telemetry_payload(glucose))

        (
            dashboard_page
            .reload()
            .fill_pump_input(pump_id)
            .click_pump_button()
        )

        new_count = dashboard_page.get_alerts_counter()

        with allure.step("Проверить увеличение счётчика тревог на 1"):
            assert new_count == initial_count + 1, (
                f"Ожидали увеличение счётчика на 1: было {initial_count}, стало {new_count}"
            )