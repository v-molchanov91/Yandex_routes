import allure
import pytest

from data.test_data import RouteType, ActiveTabImg, TabImg, Address
from pages.main_page import MainPage
from pages.type_picker_page import TypePickerPage


class TestTypePicker:

    @allure.title("Отображение блока с выбором маршрута")
    def test_check_visibility_type_picker(self, choose_route):
        type_page = TypePickerPage(choose_route)
        assert type_page.check_type_picker()

    @allure.title(
        "Отображение информации о маршруте при выборе двух одинаковых адресов"
    )
    def test_check_free_route(self, driver):
        MainPage(driver).enter_point_from_to(Address.POINT_1, Address.POINT_1)
        type_page = TypePickerPage(driver)
        assert type_page.check_price("Авто Бесплатно") and type_page.check_duration(
            "В пути 0 мин."
        )

    @allure.title("Отображение кнопки Вызов такси при выборе типа маршрута Быстрый")
    def test_fast_route_tipe(self, choose_route):
        type_page = TypePickerPage(choose_route)
        assert (
            type_page.check_active_route_tipe(RouteType.FAST)
            and type_page.check_button_call_taxi()
        )

    @pytest.mark.xfail(reason="время не изменилось")
    @allure.title("Переключение на тип маршрута Оптимальный")
    def test_change_route_tipe_on_optimus(self, choose_route):
        type_page = TypePickerPage(choose_route)
        taxi_price = type_page.get_price()
        taxi_duration = type_page.get_duration()
        type_page.click_route_type(RouteType.OPTIM)
        optim_price = type_page.get_price()
        optim_duration = type_page.get_duration()
        assert (
            type_page.check_optima_route_param()
            and optim_price != taxi_price
            and optim_duration != taxi_duration
        )

    @pytest.mark.xfail(reason="активный таб не изменился")
    @allure.title("Переключение на тип маршрута Свой")
    def test_change_route_tipe_on_self(self, choose_route):
        type_page = TypePickerPage(choose_route)
        is_tab_taxi = type_page.check_active_tab(ActiveTabImg.TAXI)
        type_page.click_route_type(RouteType.SELF)
        assert type_page.check_self_route_param() and not is_tab_taxi

    @allure.title(
        "Отображение кнопки Забронировать при выборе типа маршрута Свой - Драйв"
    )
    def test_drive_move_tipe(self, choose_route):
        type_page = TypePickerPage(choose_route)
        type_page.click_route_type(RouteType.SELF)
        type_page.click_move_type(TabImg.DRIVE)
        assert type_page.check_button_drive()
