import allure

from locators.main_page_locators import MainPageLocators
from pages.base_page import BasePage


class MainPage(BasePage):

    @allure.step('Проверям, что страница открылась и на ней есть карусель с товарами')
    def check_carousel_is_visible(self):
        carousel = self.find_element_with_wait(MainPageLocators.CAROUSEL)
        return carousel

    @allure.step('Открываем окно ввода логина и пароля')
    def open_login_window(self):
        self.click_element_with_wait(MainPageLocators.LOGIN_BUTTON)

    @allure.step('Вводим логин и пароль')
    def input_login_and_password(self, login, password):
        self.add_text_to_element(MainPageLocators.USERNAME_INPUT, login)
        self.add_text_to_element(MainPageLocators.PASSWORD_INPUT, password)

    @allure.step('Нажимаем на кнопку входа')
    def click_login_button(self):
        self.click_element_with_wait(MainPageLocators.LOGIN_BUTTON_WINDOW)

    @allure.step('Получаем имя юзера')
    def get_name_of_user(self):
        return self.get_text_from_element(MainPageLocators.NAME_OF_USER)

    @allure.step('Нажимаем на кнопку выхода')
    def click_logout_button(self):
        self.click_element_with_wait(MainPageLocators.LOGOUT_BUTTON)

    def login(self, login, password):
        self.open_login_window()
        self.input_login_and_password(login, password)
        self.click_login_button()

    def check_logout(self, login, password):
        self.login(login, password)
        self.check_element_is_disappear(MainPageLocators.MODAL_WINDOW)
        self.click_logout_button()
        with allure.step(f'Проверям, что успешно вышли из системы'):
            return self.find_element_with_wait(MainPageLocators.LOGIN_BUTTON)

    def check_login_success(self, login, password):
        self.login(login, password)
        name_of_user = self.get_name_of_user()
        with allure.step(f'Проверям, что успешно авторизовались в системе'):
            return name_of_user == f'Welcome {login}'

    def check_login_failed(self, login, password):
        self.login(login, password)
        with allure.step(f'Проверям, что не удалось авторизоваться в системе'):
            return self.check_alert()
