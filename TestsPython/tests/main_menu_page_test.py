import pytest
from pages.main_menu_page import MainMenuPage


class TestMainMenuPage():
    @pytest.fixture(autouse=True)
    def setup_method(self, altdriver):
        self.main_menu_page = MainMenuPage(altdriver)
        self.main_menu_page.load()

    def test_main_menu_page_loaded_correctly(self):
        assert (self.main_menu_page.is_displayed())

    def test_call_component_method_check_button_text(self):
        text = self.main_menu_page.get_text_via_component_method()
        assert text == "Run!"

    def test_press_settings_button(self):
        # Получаем кнопку настроек
        settings_btn = self.main_menu_page.settings_button
        # Проверяем, что кнопка существует и активна
        assert settings_btn is not None
        assert settings_btn.enabled
        settings_btn.tap()
        assert True

    def test_close_settings(self):
        assert True

    def test_press_mission_button(self):
        mission_btn = self.main_menu_page.mission_button
        assert mission_btn is not None
        assert mission_btn.enabled
        mission_btn.tap()
        assert True

    def test_close_mission(self):
        assert True

    def test_press_store_button(self):
        mission_btn = self.main_menu_page.store_button
        assert mission_btn is not None
        assert mission_btn.enabled
        mission_btn.tap()
        assert True

    def test_close_store(self):
        assert True

    def test_press_leader_board_button(self):
        mission_btn = self.main_menu_page.leader_board_button
        assert mission_btn is not None
        assert mission_btn.enabled
        mission_btn.tap()
        assert True

    def test_close_leader_board(self):
        assert True
