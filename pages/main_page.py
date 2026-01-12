import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators
from selenium.webdriver.support import expected_conditions as EC


class MainPage(BasePage):

    @allure.step("Ввод точки Откуда/Куда")
    def enter_point_from_to(self, input_from, input_to):
        self.add_text_to_element(MainPageLocators.FROM_POINT, input_from)
        self.add_text_to_element(MainPageLocators.TO_POINT, input_to)

    @allure.step("Проверяем что написано на выбранных точках на карте")
    def check_text_in_card(self, expected_addresses):
        elements = self.wait.until(
            EC.presence_of_all_elements_located(MainPageLocators.POINT_LABEL)
        )
        expected_numbers = []
        for addr in expected_addresses:
            number = "".join(filter(str.isdigit, addr.split(",")[-1].strip()))
            expected_numbers.append(number)

        actual_texts = [element.text.strip() for element in elements]

        return all(
            any(expected_num in actual for actual in actual_texts)
            for expected_num in expected_numbers
        )
        # elements = self.find_all_elements(MainPageLocators.POINT_LABEL)
        # displaying_texts = [element.text for element in elements]
        # return all(
        #     [
        #         any(substring in string for string in displaying_texts)
        #         for substring in text_list
        #     ]
        # )
