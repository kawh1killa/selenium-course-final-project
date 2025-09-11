import pytest
import sys
import os

# Добавляем путь к папке pages в sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from pages.product_page import ProductPage
from pages.basket_page import BasketPage

# ... остальные тесты ...

def test_guest_cant_see_product_in_basket_opened_from_product_page(browser):
    # Гость открывает страницу товара
    link = "http://selenium1py.pythonanywhere.com/en-gb/catalogue/the-city-and-the-stars_95/"
    page = ProductPage(browser, link)
    page.open()
    
    # Переходит в корзину по кнопке в шапке
    page.go_to_basket_page()
    basket_page = BasketPage(browser, browser.current_url)
    
    # Ожидаем, что в корзине нет товаров
    # Ожидаем, что есть текст о том что корзина пуста
    basket_page.should_be_empty_basket()