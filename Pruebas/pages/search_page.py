from selenium.webdriver.support import expected_conditions as EC
from pages.base_page import BasePage
from data.locators import SearchPageLocators
import os

html_file_path = os.path.abspath("C:/Users/Cristopher%20Linares/Documents/Chris's%20Art/Programación%20III/20187017-tarea-3/login-form.html")

class SearchPage(BasePage):

    def __init__(self, driver, wait):
        super().__init__(driver, wait)
        self.url = driver.get(f"file:///{html_file_path}")
        self.locator = SearchPageLocators

    def go_to_search_page(self):
        self.go_to_page(self.url)

    def make_a_login_fail(self, input_user: str, input_password: str):
        self.driver.find_element(*self.locator.SEARCH_INPUT_USER).send_keys(input_user)
        self.driver.save_screenshot("results/input_user.png")
        self.driver.find_element(*self.locator.SEARCH_INPUT_PASSWORD).send_keys(input_password)
        self.driver.save_screenshot("results/input_wrong_password.png")
        self.driver.find_element(*self.locator.SEARCH_LOGIN_BUTTON).click()
        self.driver.save_screenshot("results/login_fail.png")
    
    def make_a_login_pass(self, input_user: str, input_password: str):
        self.driver.find_element(*self.locator.SEARCH_INPUT_USER).send_keys(input_user)
        self.driver.save_screenshot("results/input_user.png")
        self.driver.find_element(*self.locator.SEARCH_INPUT_PASSWORD).send_keys(input_password)
        self.driver.save_screenshot("results/input_password.png")
        self.driver.find_element(*self.locator.SEARCH_LOGIN_BUTTON).click()
        self.driver.save_screenshot("results/login_pass.png")
    
    def create_a_product(self, input_code: str, input_product: str, input_price: str, input_quantity: str):
        self.driver.find_element(*self.locator.SEARCH_INPUT_CODE).send_keys(input_code)
        self.driver.save_screenshot("results/input_code.png")
        self.driver.find_element(*self.locator.SEARCH_INPUT_PRODUCT).send_keys(input_product)
        self.driver.save_screenshot("results/input_product.png")
        self.driver.find_element(*self.locator.SEARCH_INPUT_PRICE).send_keys(input_price)
        self.driver.save_screenshot("results/input_price.png")
        self.driver.find_element(*self.locator.SEARCH_INPUT_QUANTITY).send_keys(input_quantity)
        self.driver.save_screenshot("results/input_quantity.png")
        self.driver.find_element(*self.locator.SEARCH_ADD_BUTTON).click()
        self.driver.save_screenshot("results/product_created.png")
    
    def edit_a_product(self, input_code: str, input_product: str, input_price: str, input_quantity: str):
        self.driver.find_element(*self.locator.SEARCH_EDIT_BUTTON).click()
        self.driver.save_screenshot("results/edit_mode.png")
        self.driver.find_element(*self.locator.SEARCH_INPUT_CODE).send_keys(input_code)
        self.driver.save_screenshot("results/edit_code.png")
        self.driver.find_element(*self.locator.SEARCH_INPUT_PRODUCT).send_keys(input_product)
        self.driver.save_screenshot("results/edit_product.png")
        self.driver.find_element(*self.locator.SEARCH_INPUT_PRICE).send_keys(input_price)
        self.driver.save_screenshot("results/edit_price.png")
        self.driver.find_element(*self.locator.SEARCH_INPUT_QUANTITY).send_keys(input_quantity)
        self.driver.save_screenshot("results/edit_quantity.png")
        self.driver.find_element(*self.locator.SEARCH_ADD_BUTTON).click()
        self.driver.save_screenshot("results/product_edited.png")

    def delete_a_product(self):
        self.driver.find_element(*self.locator.SEARCH_DELETE_BUTTON).click()
        self.driver.save_screenshot("results/delete_mode.png")
        self.driver.find_element(*self.locator.SEARCH_OK_BUTTON).click()
        self.driver.save_screenshot("results/product_deleted.png")