BASE_URL = "https://ez-route.stand.praktikum-services.ru/"
COUNT_MAX_ACTIVE_TAB = 6
DEFAULT_TIMEOUT = 10
LONG_TIMEOUT = 40


class Address:
    POINT_1 = "Зубовский бульвар, 37"
    POINT_2 = "Хамовнический вал, 34"


class RouteType:
    FAST = "Быстрый"
    OPTIM = "Оптимальный"
    SELF = "Свой"


class ActiveTabImg:
    TAXI = "taxi-active"
    CAR = "car-active"


class TabImg:
    DRIVE = "drive"


class Tariff:
    Working = "Рабочий"
    Sleepy = "Сонный"
    Vacation = "Отпускной"
    Talkative = "Разговорчивый"
    Comforting = "Утешительный"
    Glossy = "Глянцевый"

    @staticmethod
    def tariff_list():
        return sorted(
            [
                value
                for name, value in vars(Tariff).items()
                if not name.startswith("_") and not callable(value)
            ]
        )


class ExpectedTariffDescription:
    Working = "Для деловых особ, которых отвлекают"
    Sleepy = "Для тех, кто не выспался"
    Vacation = "Если пришла пора отдохнуть"
    Talkative = "Если мысли не выходят из головы"
    Comforting = "Если хочется свернуться калачиком"
    Glossy = "Если нужно блистать"


class TariffPicture:
    Working = "/static/media/economy.61e4a774.svg"
