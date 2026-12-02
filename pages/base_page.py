from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait

from utils.logger import get_logger


class BasePage:
    """Clase base para todos los Page Objects con esperas explícitas y logging."""

    def __init__(self, driver: WebDriver, timeout: int = 10) -> None:
        self.driver = driver
        self.timeout = timeout
        self.wait = WebDriverWait(driver, timeout)
        self.logger = get_logger(self.__class__.__name__)

    def open(self, url: str) -> None:
        self.logger.info("Navegando a %s", url)
        self.driver.get(url)

    def find(self, locator: tuple[str, str]) -> WebElement:
        self.logger.info("Buscando elemento visible: %s", locator)
        return self.wait.until(EC.visibility_of_element_located(locator))

    def find_all(self, locator: tuple[str, str]) -> list[WebElement]:
        self.logger.info("Buscando todos los elementos: %s", locator)
        return self.wait.until(EC.presence_of_all_elements_located(locator))

    def click(self, locator: tuple[str, str]) -> None:
        self.logger.info("Haciendo clic en elemento: %s", locator)
        element = self.wait.until(EC.element_to_be_clickable(locator))
        element.click()

    def type_text(self, locator: tuple[str, str], text: str, mask: bool = False) -> None:
        logged_text = "***" if mask else repr(text)
        self.logger.info("Escribiendo %s en %s", logged_text, locator)
        element = self.find(locator)
        element.clear()
        if text:
            element.send_keys(text)

    def get_text(self, locator: tuple[str, str]) -> str:
        text = self.find(locator).text
        self.logger.info("Texto obtenido de %s: %r", locator, text)
        return text

    def is_visible(self, locator: tuple[str, str], timeout: int | None = None) -> bool:
        wait = self.wait if timeout is None else WebDriverWait(self.driver, timeout)
        try:
            element = wait.until(EC.visibility_of_element_located(locator))
            visible = element.is_displayed()
            self.logger.info("Visibilidad de %s: %s", locator, visible)
            return visible
        except TimeoutException:
            self.logger.info("Elemento %s no visible tras esperar", locator)
            return False

    def select_by_value(self, locator: tuple[str, str], value: str) -> None:
        self.logger.info("Seleccionando valor '%s' en %s", value, locator)
        select_element = self.find(locator)
        Select(select_element).select_by_value(value)

    def wait_for_url_contains(self, fragment: str) -> bool:
        self.logger.info("Esperando URL que contenga '%s'", fragment)
        return self.wait.until(EC.url_contains(fragment))

    def get_url(self) -> str:
        current_url = self.driver.current_url
        self.logger.info("URL actual: %s", current_url)
        return current_url

    def get_title(self) -> str:
        title = self.driver.title
        self.logger.info("Título actual de la pestaña: %r", title)
        return title
