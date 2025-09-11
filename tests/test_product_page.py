import pytest
import sys
import os
import time

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from pages.product_page import ProductPage
from pages.basket_page import BasketPage
from pages.login_page import LoginPage

# ... остальные тесты ...

class TestUserAddToBasketFromProductPage:
    @pytest.fixture(scope="function", autouse=True)
    def setup(self, browser):
        # Открываем страницу регистрации
        link = "http://selenium1py.pythonanywhere.com/accounts/login/"
        login_page = LoginPage(browser, link)
        login_page.open()
        
        # Генерируем уникальный email
        email = str(time.time()) + "@fakemail.org"
        password = "testpassword123"
        
        # Регистрируем нового пользователя
        login_page.register_new_user(email, password)
        
        # Проверяем, что пользователь залогинен
        login_page.should_be_authorized_user()

    def test_user_cant_see_success_message(self, browser):
        link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
        page = ProductPage(browser, link)
        page.open()
        page.should_not_be_success_message()

    def test_user_can_add_product_to_basket(self, browser):
        link = "http://selenium1py.pythonanywhere.com/catalogue/coders-at-work_207/"
        page = ProductPage(browser, link)
        page.open()
        page.add_to_basket()
        # Здесь можно добавить проверки добавления в корзину