from selenium.webdriver.common.by import By


class MainPageLocators:
    CAROUSEL = By.ID, 'carouselExampleIndicators'
    LOGIN_BUTTON = By.ID, 'login2'
    USERNAME_INPUT = By.ID, 'loginusername'
    PASSWORD_INPUT = By.ID, 'loginpassword'
    LOGIN_BUTTON_WINDOW = By.XPATH, '//*[contains(@class, "btn-primary") and text()="Log in"]'
    NAME_OF_USER = By.ID, 'nameofuser'
    LOGOUT_BUTTON = By.ID, 'logout2'
    MODAL_WINDOW = By.ID, 'logInModalLabel'
