import allure
from playwright.sync_api import expect

from web_practice.api.api_client import ApiClient
from web_practice.data.expected import (
    GLUCOSE_LEVEL_HIGH,
    GLUCOSE_LEVEL_LOW,
    GLUCOSE_LEVEL_NORMAL,
)
from web_practice.data.generators import (
    telemetry_payload,
    low_glucose_value,
    normal_glucose_value,
    high_glucose_value,
    boundary_low_glucose,
    boundary_high_glucose,
)
from web_practice.pages.dashboard_page import DashboardPage
from web_practice.utils.round_digit import round_glucose_value_as_dashboard


@allure.suite("UI-тесты симулятора инфузионной помпы")
@allure.sub_suite("Dashboard")
class TestDashboard:

    @allure.title("Отображение нормального значения глюкозы")
    @allure.description("Проверка значения глюкозы и подписи уровня на dashboard.")
    def test_normal_glucose_display(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = normal_glucose_value()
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
            expect(dashboard_page.glucose_level).to_have_text(GLUCOSE_LEVEL_NORMAL)

    @allure.title("Отображение низкого значения глюкозы")
    @allure.description("Проверка значения глюкозы и подписи уровня на dashboard.")
    def test_low_glucose_display(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = low_glucose_value()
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
            expect(dashboard_page.glucose_level).to_have_text(GLUCOSE_LEVEL_LOW)

    @allure.title("Отображение высокого значения глюкозы")
    @allure.description("Проверка значения глюкозы и подписи уровня на dashboard.")
    def test_high_glucose_display(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = high_glucose_value()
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
            expect(dashboard_page.glucose_level).to_have_text(GLUCOSE_LEVEL_HIGH)

    @allure.title("Отображение граничного минимального значения глюкозы")
    @allure.description("Проверка граничного значения 2.0 ммоль/л.")
    def test_boundary_low_glucose(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = boundary_low_glucose()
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
            expect(dashboard_page.glucose_level).to_have_text(GLUCOSE_LEVEL_LOW)

    @allure.title("Отображение граничного максимального значения глюкозы")
    @allure.description("Проверка граничного значения 20.0 ммоль/л.")
    def test_boundary_high_glucose(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = boundary_high_glucose()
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
            expect(dashboard_page.glucose_level).to_have_text(GLUCOSE_LEVEL_HIGH)

    @allure.title("Счётчик тревог увеличивается при низком значении глюкозы")
    @allure.description("Проверка увеличения счётчика тревог на 1.")
    def test_alerts_counter_increases_on_low_glucose(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        (
            dashboard_page
            .open()
            .fill_pump_input(pump_id)
            .click_pump_button()
        )

        initial_count = int(dashboard_page.get_alerts_counter_text() or 0)

        api_client.send_single_telemetry(pump_id, telemetry_payload(low_glucose_value()))

        (
            dashboard_page
            .reload()
            .fill_pump_input(pump_id)
            .click_pump_button()
        )

        with allure.step("Проверить увеличение счётчика тревог на 1"):
            new_count = int(dashboard_page.get_alerts_counter_text() or 0)
            assert new_count == initial_count + 1, (
                f"Ожидали увеличение счётчика на 1: было {initial_count}, стало {new_count}"
            )

    @allure.title("Счётчик тревог увеличивается при высоком значении глюкозы")
    @allure.description("Проверка увеличения счётчика тревог на 1.")
    def test_alerts_counter_increases_on_high_glucose(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        (
            dashboard_page
            .open()
            .fill_pump_input(pump_id)
            .click_pump_button()
        )

        initial_count = int(dashboard_page.get_alerts_counter_text() or 0)

        api_client.send_single_telemetry(pump_id, telemetry_payload(high_glucose_value()))

        (
            dashboard_page
            .reload()
            .fill_pump_input(pump_id)
            .click_pump_button()
        )

        with allure.step("Проверить увеличение счётчика тревог на 1"):
            new_count = int(dashboard_page.get_alerts_counter_text() or 0)
            assert new_count == initial_count + 1, (
                f"Ожидали увеличение счётчика на 1: было {initial_count}, стало {new_count}"
            )