from selenium.webdriver.common.by import By
from locators.base_locators import DynamicLocators


class TypePickerLocators:
    TYPE_PICKER = By.XPATH, "//div[@class='type-picker shown']"
    TEXT_PRICE = By.XPATH, "//div[@class='results-text']/div[@class='text']"
    TEXT_DURATION = By.XPATH, "//div[@class='results-text']/div[@class='duration']"
    ACTIVE_ROUTE = By.XPATH, "//div[@class='mode active']"
    ROUTE_TYPE = DynamicLocators(By.XPATH, "//div[@class='mode' and text()='{}']")
    ACTIVE_TAB = By.XPATH, "//div[contains(@class, 'type active')]/img"
    NOT_DISABLED_TAB = (
        By.XPATH,
        "//div[(@class='type') or (@class='type active') or (@class='type drive')]",
    )
    ACTIVE_IMG = DynamicLocators(By.XPATH, "//img[contains(@src, '{}')]")
    BUTTON_CALL_TAXI = By.XPATH, "//button[text()='Вызвать такси']"
    BUTTON_DRIVE = By.XPATH, "//button[text()='Забронировать']"
