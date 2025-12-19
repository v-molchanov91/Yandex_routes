import allure
import pytest

from data.test_data import Tariff, ExpectedTariffDescription
from pages.order_picker_page import OrderPickerPage


class TestOrderTaxi:

    @allure.title("Отображение блока с шестью тарифами")
    def test_check_all_tariff_title(self, order_taxi):
        ordep_page = OrderPickerPage(order_taxi)
        assert (
            ordep_page.check_tariffs_title()
            and len(ordep_page.get_all_active_tariffs()) == 1
        )

    @allure.title("Отображение примечаний к тарифам при наведение на тултип")
    @pytest.mark.parametrize(
        "tariff, expected_text",
        [
            (Tariff.Working, ExpectedTariffDescription.Working),
            pytest.param(
                Tariff.Sleepy,
                ExpectedTariffDescription.Sleepy,
                marks=pytest.mark.xfail(reason="Ошибка в ФР"),
            ),
            (Tariff.Vacation, ExpectedTariffDescription.Vacation),
            pytest.param(
                Tariff.Talkative,
                ExpectedTariffDescription.Talkative,
                marks=pytest.mark.xfail(reason="Ошибка в ФР"),
            ),
            (Tariff.Comforting, ExpectedTariffDescription.Comforting),
            (Tariff.Glossy, ExpectedTariffDescription.Glossy),
        ],
    )
    def test_check_tariff_title(self, order_taxi, tariff, expected_text):
        ordep_page = OrderPickerPage(order_taxi)
        result = ordep_page.get_tariff_info(tariff)
        assert result == expected_text

    @allure.title("Отображение полей для вызова такси")
    def test_check_fields_tariff_picker(self, order_taxi):
        assert OrderPickerPage(order_taxi).check_fields_tariff_picker()

    @allure.title("Отображение окна ожидания машины")
    def test_wait_working_taxi_page_window(self, order_taxi):
        ordep_page = OrderPickerPage(order_taxi)
        ordep_page.order_working_taxi()
        assert ordep_page.check_wait_taxi_page_window()

    @allure.title("Отображение окна заказа")
    def test_order_working_taxi_page_window(self, order_taxi):
        ordep_page = OrderPickerPage(order_taxi)
        ordep_page.order_working_taxi()
        ordep_page.wait_end_timer()
        assert ordep_page.check_taxi_order_page_window()

    @pytest.mark.xfail(reason="после нажатия Отменить окно не закрывается")
    @allure.title("Закрытие окна отображение окна заказа")
    def test_order_working_taxi_page_window_closed(self, order_taxi):
        ordep_page = OrderPickerPage(order_taxi)
        ordep_page.order_working_taxi()
        ordep_page.wait_end_timer()
        ordep_page.click_button_close()
        assert not ordep_page.check_taxi_order_page_window_closed()

    @allure.title("Соответствие цены в заказе с ценой в тарифк")
    def test_get_order_details(self, order_taxi):
        ordep_page = OrderPickerPage(order_taxi)
        price = ordep_page.get_price_tariff()
        ordep_page.order_working_taxi()
        ordep_page.wait_end_timer()
        ordep_page.click_button_details()
        assert price == ordep_page.get_price_in_order()
