import allure
import pytest
from playwright.sync_api import expect

from web_practice.api.api_client import ApiClient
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

    @allure.title("Кейс 1: Отображение нормального значения глюкозы")
    @allure.description("Проверка отображения значения глюкозы и подписи 'норма'")
    def test_normal_glucose_display(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = normal_glucose_value()
        api_client.send_single_telemetry(pump_id, telemetry_payload(glucose))

        with allure.step("Открыть dashboard и выбрать помпу"):
            dashboard_page.open()
            dashboard_page.fill_pump_input(pump_id)
            dashboard_page.click_pump_button()

        with allure.step("Проверить отображение значения глюкозы"):
            expect(dashboard_page.glucose_value).to_have_text(
                round_glucose_value_as_dashboard(glucose)
            )

        with allure.step("Проверить подпись уровня глюкозы"):
            expect(dashboard_page.glucose_level).to_have_text("норма")

    @allure.title("Кейс 1: Отображение низкого значения глюкозы")
    @allure.description("Проверка отображения значения глюкозы и подписи 'низкий'")
    def test_low_glucose_display(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = low_glucose_value()
        api_client.send_single_telemetry(pump_id, telemetry_payload(glucose))

        with allure.step("Открыть dashboard и выбрать помпу"):
            dashboard_page.open()
            dashboard_page.fill_pump_input(pump_id)
            dashboard_page.click_pump_button()

        with allure.step("Проверить отображение значения глюкозы"):
            expect(dashboard_page.glucose_value).to_have_text(
                round_glucose_value_as_dashboard(glucose)
            )

        with allure.step("Проверить подпись уровня глюкозы"):
            expect(dashboard_page.glucose_level).to_have_text("низкий")

    @allure.title("Кейс 1: Отображение высокого значения глюкозы")
    @allure.description("Проверка отображения значения глюкозы и подписи 'высокий'")
    def test_high_glucose_display(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = high_glucose_value()
        api_client.send_single_telemetry(pump_id, telemetry_payload(glucose))

        with allure.step("Открыть dashboard и выбрать помпу"):
            dashboard_page.open()
            dashboard_page.fill_pump_input(pump_id)
            dashboard_page.click_pump_button()

        with allure.step("Проверить отображение значения глюкозы"):
            expect(dashboard_page.glucose_value).to_have_text(
                round_glucose_value_as_dashboard(glucose)
            )

        with allure.step("Проверить подпись уровня глюкозы"):
            expect(dashboard_page.glucose_level).to_have_text("высокий")

    @allure.title("Кейс 1: Граничное минимальное значение глюкозы")
    @allure.description("Проверка граничного значения 2.0 ммоль/л")
    def test_boundary_low_glucose(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = boundary_low_glucose()
        api_client.send_single_telemetry(pump_id, telemetry_payload(glucose))

        with allure.step("Открыть dashboard и выбрать помпу"):
            dashboard_page.open()
            dashboard_page.fill_pump_input(pump_id)
            dashboard_page.click_pump_button()

        with allure.step("Проверить отображение значения глюкозы"):
            expect(dashboard_page.glucose_value).to_have_text(
                round_glucose_value_as_dashboard(glucose)
            )

        with allure.step("Проверить подпись уровня глюкозы"):
            expect(dashboard_page.glucose_level).to_have_text("низкий")

    @allure.title("Кейс 1: Граничное максимальное значение глюкозы")
    @allure.description("Проверка граничного значения 20.0 ммоль/л")
    def test_boundary_high_glucose(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        glucose = boundary_high_glucose()
        api_client.send_single_telemetry(pump_id, telemetry_payload(glucose))

        with allure.step("Открыть dashboard и выбрать помпу"):
            dashboard_page.open()
            dashboard_page.fill_pump_input(pump_id)
            dashboard_page.click_pump_button()

        with allure.step("Проверить отображение значения глюкозы"):
            expect(dashboard_page.glucose_value).to_have_text(
                round_glucose_value_as_dashboard(glucose)
            )

        with allure.step("Проверить подпись уровня глюкозы"):
            expect(dashboard_page.glucose_level).to_have_text("высокий")

    @allure.title("Кейс 2: Счётчик тревог увеличивается при низком значении")
    @allure.description("Проверка увеличения счётчика тревог при отправке низкого значения глюкозы")
    def test_alerts_counter_increases_on_low_glucose(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        with allure.step("Открыть dashboard и выбрать помпу"):
            dashboard_page.open()
            dashboard_page.fill_pump_input(pump_id)
            dashboard_page.click_pump_button()

        with allure.step("Получить начальное значение счётчика тревог"):
            initial_counter = dashboard_page.get_alerts_counter_text()
            initial_count = int(initial_counter) if initial_counter else 0

        with allure.step("Отправить низкое значение глюкозы через API"):
            api_client.send_single_telemetry(pump_id, telemetry_payload(low_glucose_value()))

        with allure.step("Обновить страницу"):
            dashboard_page.page.reload()
            dashboard_page.fill_pump_input(pump_id).click_pump_button()

        with allure.step("Проверить увеличение счётчика тревог"):
            new_counter = dashboard_page.get_alerts_counter_text()
            new_count = int(new_counter) if new_counter else 0
            assert new_count == initial_count + 1, (
                f"Ожидали увеличение счётчика на 1: было {initial_count}, стало {new_count}"
            )

    @allure.title("Кейс 2: Счётчик тревог увеличивается при высоком значении")
    @allure.description("Проверка увеличения счётчика тревог при отправке высокого значения глюкозы")
    def test_alerts_counter_increases_on_high_glucose(
        self,
        pump_id: str,
        dashboard_page: DashboardPage,
        api_client: ApiClient,
    ):
        with allure.step("Открыть dashboard и выбрать помпу"):
            dashboard_page.open()
            dashboard_page.fill_pump_input(pump_id)
            dashboard_page.click_pump_button()

        with allure.step("Получить начальное значение счётчика тревог"):
            initial_counter = dashboard_page.get_alerts_counter_text()
            initial_count = int(initial_counter) if initial_counter else 0

        with allure.step("Отправить высокое значение глюкозы через API"):
            api_client.send_single_telemetry(pump_id, telemetry_payload(high_glucose_value()))

        with allure.step("Обновить страницу"):
            dashboard_page.page.reload()
            dashboard_page.fill_pump_input(pump_id).click_pump_button()

        with allure.step("Проверить увеличение счётчика тревог"):
            new_counter = dashboard_page.get_alerts_counter_text()
            new_count = int(new_counter) if new_counter else 0
            assert new_count == initial_count + 1, (
                f"Ожидали увеличение счётчика на 1: было {initial_count}, стало {new_count}"
            )