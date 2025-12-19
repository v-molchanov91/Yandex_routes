from selenium.webdriver.common.by import By
from locators.base_locators import DynamicLocators


class OrderPickerLocators:
    TARIFF_TITLE = By.XPATH, "//div[@class='tcard-title']"
    TARIFF_TEXT = DynamicLocators(
        By.XPATH, "//div[@class='tcard-title' and text()='{}']"
    )
    ACTIVE_TARIFF_TITLE = By.XPATH, "//div[@class='tcard active']"

    TOOLTIP = (
        By.XPATH,
        "//div[@class='tcard active']//button[@class='i-button tcard-i active']",
    )
    MODAL_WINDOW = (
        By.XPATH,
        "//div[@class='tcard active']//div[@class='i-floating']//div[@class='i-dPrefix']",
    )

    TELEPHONE = By.XPATH, "//div[contains(text(),'Телефон')]"
    PAYMENT_METHOD = By.XPATH, "//div[@class='pp-text' and (text()='Способ оплаты')]"
    COMMENT = By.XPATH, "//label[text()='Комментарий водителю...']"
    ORDER_REQUIREMENTS = By.XPATH, "//div[text()='Требования к заказу']"
    BOOK_BUTTON = By.XPATH, "//span[text()='Ввести номер и заказать']"
    SLIDER = (By.XPATH, "//span[@class='slider round']")

    TEXT_FIND_CAR = By.XPATH, "//div[text()='Поиск машины']"
    TIMER = By.XPATH, "//div[@class='order-header-time']"
    BUTTON_CANCEL = By.XPATH, "//div[@class='order-btn-group']//div[text()='Отменить']"
    BUTTON_DETAILS = (
        By.XPATH,
        "//button[@class='order-button']//img[@src='/static/media/burger.7f0605c2.svg']",
    )

    TEXT_GO_CAR = By.XPATH, "//div[text()=' мин. и приедет']"
    ICON_CAR = DynamicLocators(By.XPATH, "//img[contains(@src, '{}')]")
    NUMBER = By.XPATH, "//div[@class='number']"
    DRIVER_NAME = By.XPATH, "//div[@class='order-btn-group'][1]//div[2]"
    DRIVER_PICTURE = (
        By.XPATH,
        "//div[@class='order-btn-group'][1]//img[contains(@src, '')]",
    )
    DRIVER_RATING = (
        By.XPATH,
        "//div[@class='order-btn-group'][1]//div[@class='order-btn-rating']",
    )

    ORDER_BODY = By.XPATH, "//div[@class='order-body']"
    PRICE = By.XPATH, "//div[@class='tcard-price']"
    PRICE_IN_DETAILS = By.XPATH, "//div[contains(text(),'Стоимость')]"
