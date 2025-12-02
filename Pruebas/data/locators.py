from selenium.webdriver.common.by import By

class SearchPageLocators:
    SEARCH_INPUT_USER = (By.XPATH, "//*[@id='userName']")
    SEARCH_INPUT_PASSWORD = (By.XPATH, "//*[@id='password']")
    SEARCH_LOGIN_BUTTON = (By.XPATH, "//*[@id='loginBtn']")
    SEARCH_INPUT_CODE = (By.XPATH, "//*[@id='code']")
    SEARCH_INPUT_PRODUCT = (By.XPATH, "//*[@id='productName']")
    SEARCH_INPUT_PRICE = (By.XPATH, "//*[@id='price']")
    SEARCH_INPUT_QUANTITY = (By.XPATH, "//*[@id='quantity']")
    SEARCH_ADD_BUTTON = (By.XPATH, "//*[@id='addBtn']")
    SEARCH_EDIT_BUTTON = (By.XPATH, "//*[@id='editBtn']")
    SEARCH_DELETE_BUTTON = (By.XPATH, "//*[@id='delBtn']")
    SEARCH_OK_BUTTON = (By.LINK_TEXT, 'OK')