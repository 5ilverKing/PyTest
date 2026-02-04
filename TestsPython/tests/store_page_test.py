import pytest
from pages.store_page import StorePage


class TestStorePage():
    @pytest.fixture(autouse=True)
    def setup_method(self, altdriver):
        self.store_page = StorePage(altdriver)
        self.store_page.load()

    def test_store_page_loaded_correctly(self):
        assert (self.store_page.is_displayed())

    def test_press_store_title(self):
        mission_btn = self.store_page.store_title
        assert mission_btn is not None
        assert mission_btn.enabled
        mission_btn.tap()
        assert True

    def test_call_component_property_get_buy_magnet(self):
        assert self.store_page.get_buy_magnet()

    def test_buy_magnet(self):
        assert self.store_page.buy_magnet()
