import allure
import pytest

import data


class TestMainPage:

    @allure.title('Проверка, что главная страница отображается корректно')
    def test_is_main_page_open(self, main_page):
        check_carousel_is_visible = main_page.check_carousel_is_visible()
        assert check_carousel_is_visible.is_displayed(), 'Главная страница не отобразилась'

    @pytest.mark.parametrize(
        'login, password, method, description',
        [
            (data.USERNAME_LOGIN, data.PASSWORD, 'success', 'не удалось войти в систему'),
            (data.WRONG_USERNAME, data.WRONG_PASSWORD, 'failed', 'произошел успешный вход')
        ],
        ids=['success_login', 'failed_login']
    )
    @allure.title('Проверка входа в систему')
    def test_login(self, main_page, login, password, method, description):
        method_map = {
            'success': main_page.check_login_success,
            'failed': main_page.check_login_failed
        }
        method = method_map.get(method, main_page.check_login_success)
        assert method(login=login, password=password), description

    @allure.title('Проверка выхода из системы')
    def test_logout(self, main_page):
        assert main_page.check_logout(login=data.USERNAME_LOGIN, password=data.PASSWORD)
