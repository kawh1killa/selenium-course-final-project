from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.common.action_chains import ActionChains
from .locators import BasePageLocators

class BasePage:
    def __init__(self, browser, url, timeout=10):
        self.browser = browser
        self.url = url
        self.browser.implicitly_wait(timeout)
    
    def open(self):
        self.browser.get(self.url)
    
    def go_to_login_page(self):
        self._click_element(*BasePageLocators.LOGIN_LINK)
    
    def go_to_basket_page(self):
        self._click_element(*BasePageLocators.BASKET_LINK)
    
    def _click_element(self, how, what, timeout=10):
        """Безопасный клик с прокруткой и ожиданием"""
        try:
            element = WebDriverWait(self.browser, timeout).until(
                EC.element_to_be_clickable((how, what))
            )
            self.browser.execute_script("arguments[0].scrollIntoView();", element)
            element.click()
        except TimeoutException:
            # Попробуем клик через JavaScript как запасной вариант
            element = self.browser.find_element(how, what)
            self.browser.execute_script("arguments[0].click();", element)
    
    def should_be_login_link(self):
        assert self.is_element_present(*BasePageLocators.LOGIN_LINK), "Login link is not presented"
    
    def should_be_authorized_user(self):
        assert self.is_element_present(*BasePageLocators.USER_ICON), "User icon is not presented, probably unauthorised user"
    
    def is_element_present(self, how, what):
        try:
            self.browser.find_element(how, what)
        except NoSuchElementException:
            return False
        return True
    
    def is_not_element_present(self, how, what, timeout=4):
        try:
            WebDriverWait(self.browser, timeout).until(EC.presence_of_element_located((how, what)))
        except TimeoutException:
            return True
        return False
    
    def is_disappeared(self, how, what, timeout=4):
        try:
            WebDriverWait(self.browser, timeout, 1, TimeoutException).until_not(
                EC.presence_of_element_located((how, what)))
        except TimeoutException:
            return False
        return True