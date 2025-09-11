import pytest
import sys
import os

# Добавляем путь к папке pages в sys.path
sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

from pages.main_page import MainPage
from pages.basket_page import BasketPage

def test_guest_cant_see_product_in_basket_opened_from_main_page(browser):
    # Гость открывает главную страницу
    link = "http://selenium1py.pythonanywhere.com/"
    page = MainPage(browser, link)
    page.open()
    
    # Переходит в корзину по кнопке в шапке сайта
    page.go_to_basket_page()
    basket_page = BasketPage(browser, browser.current_url)
    
    # Ожидаем, что в корзине нет товаров
    # Ожидаем, что есть текст о том что корзина пуста
    basket_page.should_be_empty_basket()