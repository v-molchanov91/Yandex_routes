import allure
from selenium.webdriver.common.action_chains import ActionChains
from data.test_data import Tariff, TariffPicture, LONG_TIMEOUT, DEFAULT_TIMEOUT
from locators.order_picker_locators import OrderPickerLocators
from pages.base_page import BasePage


class OrderPickerPage(BasePage):

    @allure.step("Находим все названия тарифов")
    def get_all_tariffs_title(self):
        elements = self.find_all_elements(OrderPickerLocators.TARIFF_TITLE)
        return sorted([element.text for element in elements])

    @allure.step("Находим все активные тарифы")
    def get_all_active_tariffs(self):
        elements = self.find_all_elements(OrderPickerLocators.ACTIVE_TARIFF_TITLE)
        return elements

    @allure.step("Проверяем названия тарифов")
    def check_tariffs_title(self):
        return self.get_all_tariffs_title() == Tariff.tariff_list()

    @allure.step("Читаем текст на тултипе")
    def get_tariff_info(self, text: str):
        locator = OrderPickerLocators.TARIFF_TEXT.format(text)
        self.click_element(locator)

        tooltip_icon = self.find_visible_element(OrderPickerLocators.TOOLTIP)

        action = ActionChains(self.driver)
        action.move_to_element(tooltip_icon)
        action.perform()

        modal = self.find_visible_element(
            OrderPickerLocators.MODAL_WINDOW, timeout=DEFAULT_TIMEOUT
        )
        return modal.text

    @allure.step("Проверяем видимость полей для оформления заказа")
    def check_fields_tariff_picker(self):
        telephone = self.find_visible_element(OrderPickerLocators.TELEPHONE)
        payment = self.find_visible_element(OrderPickerLocators.PAYMENT_METHOD)
        comment = self.find_visible_element(OrderPickerLocators.COMMENT)
        requirements = self.find_visible_element(OrderPickerLocators.ORDER_REQUIREMENTS)
        button = self.find_visible_element(OrderPickerLocators.BOOK_BUTTON)
        return all([telephone, payment, comment, requirements, button])

    @allure.step("Выбираем опцию 'Столик для ноутбука'")
    def notepad_table_on(self):
        self.click_element(OrderPickerLocators.ORDER_REQUIREMENTS)
        self.scroll_to_element(OrderPickerLocators.ORDER_REQUIREMENTS)
        self.click_element(OrderPickerLocators.SLIDER)

    @allure.step("Оформляем такси - рабочий")
    def order_working_taxi(self):
        locator = OrderPickerLocators.TARIFF_TEXT.format(Tariff.Working)
        self.click_element(locator)
        self.notepad_table_on()
        self.click_element(OrderPickerLocators.BOOK_BUTTON)

    @allure.step("Проверяем компоненты в окне ожидания такси")
    def check_wait_taxi_page_window(self):
        text = self.find_visible_element(OrderPickerLocators.TEXT_FIND_CAR)
        timer = self.find_visible_element(OrderPickerLocators.TIMER)
        button_cansel = self.find_visible_element(OrderPickerLocators.BUTTON_CANCEL)
        button_details = self.find_visible_element(OrderPickerLocators.BUTTON_DETAILS)
        return all([text, timer, button_cansel, button_details])

    @allure.step("Дожидаемся окончания таймера")
    def wait_end_timer(self):
        self.wait_element_close(locator=OrderPickerLocators.TIMER, timeout=LONG_TIMEOUT)

    @allure.step("Проверяем компоненты в окне заказа")
    def check_taxi_order_page_window(self):
        text = self.find_visible_element(OrderPickerLocators.TEXT_GO_CAR)
        car_locator = OrderPickerLocators.ICON_CAR.format(TariffPicture.Working)
        car = self.find_visible_element(car_locator)
        number = self.find_visible_element(OrderPickerLocators.NUMBER)
        name = self.find_visible_element(OrderPickerLocators.DRIVER_NAME)
        rating = self.find_visible_element(OrderPickerLocators.DRIVER_RATING)
        picture = self.find_visible_element(OrderPickerLocators.DRIVER_PICTURE)
        button_cansel = self.find_visible_element(OrderPickerLocators.BUTTON_CANCEL)
        button_details = self.find_visible_element(OrderPickerLocators.BUTTON_DETAILS)
        return all(
            [
                text,
                car_locator,
                car,
                number,
                name,
                rating,
                picture,
                button_cansel,
                button_details,
            ]
        )

    @allure.step("Жмем кнопку закрытия окна")
    def click_button_close(self):
        self.click_element(OrderPickerLocators.BUTTON_CANCEL)

    @allure.step("Жмем кнопку отображения деталей")
    def click_button_details(self):
        self.click_element(OrderPickerLocators.BUTTON_DETAILS)

    @allure.step("Проверяем закрыто ли окно")
    def check_taxi_order_page_window_closed(self):
        element = self.find_element(OrderPickerLocators.ORDER_BODY)
        return element.is_displayed()

    @allure.step("Смотрим цену тарифа")
    def get_price_tariff(self):
        price = self.find_visible_element(OrderPickerLocators.PRICE)
        numbers = "".join(filter(str.isdigit, price.text))
        return int(numbers) if numbers else 0

    @allure.step("Смотрим цену в заказе")
    def get_price_in_order(self):
        price = self.find_visible_element(OrderPickerLocators.PRICE_IN_DETAILS)
        numbers = "".join(filter(str.isdigit, price.text))
        return int(numbers) if numbers else 0
