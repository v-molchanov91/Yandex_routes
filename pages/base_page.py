import allure
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.support import expected_conditions as EC
from selenium.common.exceptions import TimeoutException
from data.test_data import DEFAULT_TIMEOUT, LONG_TIMEOUT


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(self.driver, DEFAULT_TIMEOUT)

    def find_element(self, locator):
        return self.driver.find_element(*locator)

    @allure.step("Находим видимый элемент")
    def find_visible_element(self, locator, timeout=DEFAULT_TIMEOUT):
        try:
            wait = WebDriverWait(self.driver, timeout)
            element = wait.until(EC.visibility_of_element_located(locator))
            return element
        except TimeoutException:
            allure.attach(
                self.driver.get_screenshot_as_png(),
                name=f"element_not_visible_{locator[1]}",
                attachment_type=allure.attachment_type.PNG,
            )
            raise AssertionError(f"Element {locator} is not visible")

    @allure.step("Находим не видимый элемент")
    def find_invisibility_element(self, locator):
        element = self.wait.until(EC.invisibility_of_element_located(locator))
        return element

    @allure.step("Получаем значение поля")
    def get_element_value(self, locator):
        element_value = self.find_visible_element(locator)
        return element_value.get_attribute("value")

    @allure.step("Находим все элементы")
    def find_all_elements(self, locator):
        elements = self.wait.until(EC.presence_of_all_elements_located(locator))
        return elements

    @allure.step("Скроллим до нужного элемента")
    def scroll_to_element(self, locator):
        element = self.find_visible_element(locator)
        self.driver.execute_script(
            "window.scrollTo(0, arguments[0].offsetTop);", element
        )

    @allure.step("Кликаем на элемент")
    def click_element(self, locator):
        element = self.find_visible_element(locator)
        element.click()

    @allure.step("Кликаем на кликабельный элемент")
    def click_button(self, locator):
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    @allure.step("Заполняем инпут")
    def add_text_to_element(self, locator, text):
        element = self.find_visible_element(locator)
        element.clear()
        element.send_keys(text)

    @allure.step("Получаем текущий урл")
    def current_url(self):
        return self.driver.current_url

    @allure.step("Получение текста")
    def get_text(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.text

    @allure.step("Проверка отображения элемента")
    def check_displaying_of_element(self, locator):
        element = self.wait.until(EC.visibility_of_element_located(locator))
        return element.is_displayed()

    @allure.step("Ждем появление элемента")
    def element_present(self, locator):
        return self.wait.until(EC.presence_of_element_located(locator))

    @allure.step("Ждем исчезновение элемента")
    def wait_element_close(self, locator, timeout=LONG_TIMEOUT):
        custom_wait = WebDriverWait(self.driver, timeout)
        return custom_wait.until(EC.invisibility_of_element_located(locator))

    @allure.step("Наводим курсор на элемент")
    def hover_to_element(self, locator):
        info_icon = self.find_visible_element(locator)
        ActionChains(self.driver).move_to_element(info_icon).perform()

    def wait_for_element_after_hover(
        self, hover_locator, target_locator, timeout=DEFAULT_TIMEOUT
    ):
        self.hover_to_element(hover_locator)
        return self.find_visible_element(target_locator, timeout=timeout)
