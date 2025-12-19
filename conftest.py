import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.support.wait import WebDriverWait
from data.test_data import BASE_URL, Address
from pages.main_page import MainPage
from pages.type_picker_page import TypePickerPage
from locators.order_picker_locators import OrderPickerLocators


@pytest.fixture(scope="function")
def driver():
    options = Options()
    driver = webdriver.Chrome(options=options)
    driver.set_window_size(1920, 1080)
    driver.get(BASE_URL)
    yield driver
    driver.quit()


@pytest.fixture()
def choose_route(driver):
    main_page = MainPage(driver)
    main_page.enter_point_from_to(Address.POINT_1, Address.POINT_2)
    return driver


@pytest.fixture()
def order_taxi(choose_route):
    type_picker = TypePickerPage(choose_route)
    type_picker.click_call_taxi_button()

    wait = WebDriverWait(choose_route, 10)
    wait.until(
        lambda driver: len(driver.find_elements(*OrderPickerLocators.TARIFF_TITLE)) == 6
    )
    return choose_route
