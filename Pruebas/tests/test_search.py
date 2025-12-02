# coding=utf-8
import os
import pytest
from pages.search_page import SearchPage
from tests.base_test import BaseTest
from dotenv import load_dotenv

load_dotenv()

class TestSearch(BaseTest):

    @pytest.fixture
    def load_pages(self):
        username = os.getenv("USERNAME")
        password = os.getenv("PASSWORD")
        failpassword = os.getenv("FAIL_PASSWORD")
        code = os.getenv("CODE")
        product = os.getenv("PRODUCT")
        price = os.getenv("PRICE")
        quantity = os.getenv("QUANTITY")
        editcode = os.getenv("E_CODE")
        editproduct = os.getenv("E_PRODUCT")
        editprice = os.getenv("E_PRICE")
        editquantity = os.getenv("E_QUANTITY")

        self.page = SearchPage(self.driver, self.wait)
        self.page.go_to_search_page()
        return username, password, failpassword, code, product, price, quantity, editcode, editproduct, editprice, editquantity

    def test_login_fail(self, load_pages):
        username, failpassword = load_pages
        self.page.make_a_login_fail(username, failpassword)

    def test_login_pass(self, load_pages):
        username, password = load_pages
        self.page.make_a_login_pass(username, password)
    
    def test_create_product(self, load_pages):
        code, product, price, quantity = load_pages
        self.page.create_a_product(code, product, price, quantity)
    
    def test_edit_product(self, load_pages):
        editcode, editproduct, editprice, editquantity = load_pages
        self.page.edit_a_product(editcode, editproduct, editprice, editquantity)

    def test_delete_product(self):
        self.page.delete_a_product()

