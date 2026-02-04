from pages.base_page import BasePage
from alttester import By


class StorePage(BasePage):
    def __init__(self, altdriver):
        BasePage.__init__(self, altdriver)

    def load(self):
        self.altdriver.load_scene('Shop')

    @property
    def store_title(self):
        return self.altdriver.wait_for_object(By.NAME, 'StoreTitle', timeout=2)

    @property
    def store_item(self):
        return self.altdriver.wait_for_object(By.NAME, 'Item', timeout=2)

    @property
    def store_character(self):
        return self.altdriver.wait_for_object(By.NAME, 'Character', timeout=2)

    @property
    def store_accesories(self):
        return self.altdriver.wait_for_object(By.NAME, 'Accesories', timeout=2)

    @property
    def store_themes(self):
        return self.altdriver.wait_for_object(By.NAME, 'Themes', timeout=2)

    @property
    def store_button_prem(self):
        return self.altdriver.wait_for_object(By.NAME, 'Button', timeout=2)

    def is_displayed(self):
        return self.store_title \
               and self.store_item \
               and self.store_character \
               and self.store_accesories \
               and self.store_themes \
               and self.store_button_prem

    def press_store_button(self):
        self.store_button.tap()

    def press_store_title(self):
        self.store_title.tap()

    def get_buy_magnet(self):
        result = self.altdriver.wait_for_object(
            By.PATH,
            "/Canvas/Background/ItemsList/Container/ItemEntry(Clone)/NamePriceButtonZone/PriceButtonZone/BuyButton",
            timeout=3
        )
        onClick_value = result.get_component_property("UnityEngine.UI.Button", "onClick", "UnityEngine.UI")
        return {"onClick_property": onClick_value, "method": "get_component_property"}

    def buy_magnet(self):
        buy_button = self.altdriver.wait_for_object(
            By.PATH,
            "/Canvas/Background/ItemsList/Container/ItemEntry(Clone)/NamePriceButtonZone/PriceButtonZone/BuyButton",
            timeout=3
        )
        buy_button.click()
        return True

