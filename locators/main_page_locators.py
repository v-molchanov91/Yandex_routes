from selenium.webdriver.common.by import By


class MainPageLocators:
    FROM_POINT = (By.XPATH, ".//input[@id='from']")
    TO_POINT = (By.XPATH, ".//input[@id='to']")
    CLEAN_FROM = (By.XPATH, ".//label[@for='from']/following-sibling::button")
    CLEAN_TO = (By.XPATH, ".//label[@for='to']/following-sibling::button")
    POINT_LABEL = (By.XPATH, "//ymaps[contains(@class, 'route-pin__text')]")
