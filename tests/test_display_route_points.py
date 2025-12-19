import allure
from data.test_data import Address
from pages.main_page import MainPage


class TestDisplayiRoutePoints:

    @allure.title(
        "Отображение точек начала и конца маршрута если ввести два разных адреса"
    )
    def test_check_visibility_labels(self, driver):
        main_page = MainPage(driver)
        main_page.enter_point_from_to(Address.POINT_1, Address.POINT_2)
        assert main_page.check_text_in_card([Address.POINT_1, Address.POINT_2])
