import allure

from data.test_data import (
    ActiveTabImg,
    RouteType,
    COUNT_MAX_ACTIVE_TAB,
    DEFAULT_TIMEOUT,
)
from locators.type_picker_locators import TypePickerLocators
from pages.base_page import BasePage


class TypePickerPage(BasePage):
    @allure.step("Выбираем тип маршрута")
    def click_route_type(self, route_type):
        locator = TypePickerLocators.ROUTE_TYPE.format(route_type)
        self.click_element(locator)

    @allure.step("Выбираем тип передвижения")
    def click_move_type(self, text: str):
        locator = TypePickerLocators.ACTIVE_IMG.format(text)
        self.click_element(locator)

    @allure.step("Жмем Вызвать такси")
    def click_call_taxi_button(self):
        self.click_element(TypePickerLocators.BUTTON_CALL_TAXI)

    @allure.step("Находим цену")
    def get_price(self):
        element = self.find_visible_element(TypePickerLocators.TEXT_PRICE)
        return element.text

    @allure.step("Находим длительность маршрута")
    def get_duration(self):
        element = self.find_visible_element(TypePickerLocators.TEXT_DURATION)
        return element.text

    @allure.step("Находим все разблокрованные табы")
    def get_all_active_tabs(self):
        elements = self.find_all_elements(TypePickerLocators.NOT_DISABLED_TAB)
        return elements

    # check

    @allure.step("Проверяем наличие блока с выбором маршрута")
    def check_type_picker(self):
        element = self.find_visible_element(TypePickerLocators.TYPE_PICKER)
        return element.is_displayed()

    @allure.step("Проверяем длительность маршрута")
    def check_duration(self, text):
        element = self.find_visible_element(TypePickerLocators.TEXT_DURATION)
        return element.text == text

    @allure.step("Проверяем цену")
    def check_price(self, text):
        element = self.find_visible_element(TypePickerLocators.TEXT_PRICE)
        return element.text == text

    @allure.step("Проверяем наличие кнопки Вызвать такси")
    def check_button_call_taxi(self):
        element = self.find_visible_element(TypePickerLocators.BUTTON_CALL_TAXI)
        return element.is_displayed()

    @allure.step("Проверяем наличие кнопки Забронировать")
    def check_button_drive(self):
        element = self.find_visible_element(TypePickerLocators.BUTTON_DRIVE)
        return element.is_displayed()

    @allure.step("Проверяем активный таб")
    def check_active_tab(self, text: str):
        locator = TypePickerLocators.ACTIVE_IMG.format(text)
        element = self.find_visible_element(locator)
        return text in element.get_attribute("src")

    @allure.step("Находим активный вид маршрута")
    def check_active_route_tipe(self, text):
        element = self.find_visible_element(TypePickerLocators.ACTIVE_ROUTE)
        return element.text == text

    @allure.step("Проверяем активные элементы для типа маршрута Оптимальный")
    def check_optima_route_param(self):
        return all(
            [
                self.check_active_route_tipe(RouteType.OPTIM),
                self.check_active_tab(ActiveTabImg.CAR),
            ]
        )

    @allure.step("Проверяем активные элементы для типа маршрута Свой")
    def check_self_route_param(self):
        return all(
            [
                self.check_active_route_tipe(RouteType.SELF),
                len(self.get_all_active_tabs()) == COUNT_MAX_ACTIVE_TAB,
            ]
        )
