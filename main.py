from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
from kivy.core.window import Window
from kivy.graphics import Color, Rectangle
from kivy.metrics import dp
from kivy.uix.screenmanager import ScreenManager, Screen
Window.clearcolor = (0.07, 0.07, 0.07, 1)
BLUE = (0.13, 0.59, 0.95, 1)
DARK = (0.07, 0.07, 0.07, 1)
WHITE = (1, 1, 1, 1)
GRAY = (0.18, 0.18, 0.18, 1)
class MiftahButton(Button):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.background_normal = ""
        self.background_down = ""
        self.background_color = BLUE
        self.color = WHITE
        self.font_size = 20
        self.size_hint_y = None
        self.height = dp(70)
class MiftahInput(TextInput):
    def __init__(self, hint="", **kwargs):
        super().__init__(**kwargs)
        self.hint_text = hint
        self.multiline = False
        self.font_size = 18
        self.foreground_color = WHITE
        self.hint_text_color = (0.65, 0.65, 0.65, 1)
        self.background_color = GRAY
        self.cursor_color = BLUE
        self.padding = [dp(15), dp(18)]
        self.size_hint_y = None
        self.height = dp(60)
class MiftahScreen(Screen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        with self.canvas.before:
            Color(*DARK)
            self.bg = Rectangle(pos=self.pos, size=self.size)
        self.bind(pos=self.update_bg, size=self.update_bg)
        self.layout = BoxLayout(orientation="vertical", padding=dp(15), spacing=dp(12))
        self.add_widget(self.layout)
    def update_bg(self, *args):
        self.bg.pos = self.pos
        self.bg.size = self.size
    def add_title(self, title):
        self.layout.add_widget(Label(text=title, font_size=25, bold=True, color=WHITE, size_hint_y=None, height=dp(65)))
    def add_back(self):
        back = MiftahButton(text="Back to Home")
        back.bind(on_release=lambda x: setattr(self.manager, "current", "home"))
        self.layout.add_widget(back)
    def add_input(self, hint):
        field = MiftahInput(hint=hint)
        self.layout.add_widget(field)
        return field
    def add_button(self, text, callback=None):
        button = MiftahButton(text=text)
        if callback:
            button.bind(on_release=callback)
        self.layout.add_widget(button)
        return button
    def add_message(self, message):
        self.layout.add_widget(Label(text=message, color=WHITE, font_size=16, size_hint_y=None, height=dp(45)))
class HomeScreen(MiftahScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.add_title("MIFTAH v2.1")
        self.layout.add_widget(Label(text="All Services - English", color=WHITE, font_size=18, size_hint_y=None, height=dp(40)))
        scroll = ScrollView()
        buttons = BoxLayout(orientation="vertical", spacing=dp(12), size_hint_y=None)
        buttons.bind(minimum_height=buttons.setter("height"))
        services = [("Sudani Recharge", "sudani"), ("Zain Recharge", "zain"), ("MTN Recharge", "mtn"), ("Electricity - NEA", "electricity"), ("Internet Packages", "internet"), ("Bank Transfer", "bank"), ("Games", "games")]
        for title, screen_name in services:
            button = MiftahButton(text=title)
            button.bind(on_release=lambda instance, name=screen_name: setattr(self.manager, "current", name))
            buttons.add_widget(button)
        scroll.add_widget(buttons)
        self.layout.add_widget(scroll)
class RechargeScreen(MiftahScreen):
    def __init__(self, service, **kwargs):
        super().__init__(**kwargs)
        self.service = service
        self.selected_amount = 0
        self.add_title(service + " Recharge")
        self.phone = self.add_input("Enter Phone Number")
        self.layout.add_widget(Label(text="Select Recharge Amount", color=WHITE, font_size=18, size_hint_y=None, height=dp(45)))
        for amount in [100, 500, 1000, 5000]:
            button = self.add_button(str(amount), lambda instance, value=amount: self.select_amount(value))
        self.amount_label = Label(text="Selected Amount: 0", color=WHITE, font_size=18, size_hint_y=None, height=dp(45))
        self.layout.add_widget(self.amount_label)
        self.add_button("Pay", self.pay)
        self.add_back()
    def select_amount(self, amount):
        self.selected_amount = amount
        self.amount_label.text = "Selected Amount: " + str(amount)
    def pay(self, instance):
        if not self.phone.text.strip():
            self.add_message("Please enter a phone number.")
        elif self.selected_amount <= 0:
            self.add_message("Please select an amount.")
        else:
            self.add_message("Payment is not connected. Please use an official provider.")
class ElectricityScreen(MiftahScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.add_title("Electricity - NEA")
        self.meter = self.add_input("Enter Meter Number")
        self.amount = self.add_input("Enter Amount")
        self.add_button("Pay", self.pay)
        self.add_back()
    def pay(self, instance):
        if not self.meter.text.strip():
            self.add_message("Please enter your meter number.")
        elif not self.amount.text.strip():
            self.add_message("Please enter an amount.")
        elif not self.amount.text.isdigit():
            self.add_message("Please enter a valid amount.")
        else:
            self.add_message("Payment is not connected. Please use an official service.")
class InternetScreen(MiftahScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.add_title("Internet Packages")
        self.add_message("Select Network and Package")
        packages = ["Sudani - Daily", "Sudani - Weekly", "Sudani - Monthly", "Zain - Daily", "Zain - Weekly", "Zain - Monthly", "MTN - Daily", "MTN - Weekly", "MTN - Monthly"]
        self.selected_package = ""
        for package in packages:
            self.add_button(package, lambda instance, p=package: self.select_package(p))
        self.package_label = Label(text="No package selected", color=WHITE, font_size=18, size_hint_y=None, height=dp(50))
        self.layout.add_widget(self.package_label)
        self.phone = self.add_input("Enter Phone Number")
        self.add_button("Continue", self.continue_purchase)
        self.add_back()
    def select_package(self, package):
        self.selected_package = package
        self.package_label.text = "Selected: " + package
    def continue_purchase(self, instance):
        if not self.selected_package:
            self.add_message("Please select a package.")
        elif not self.phone.text.strip():
            self.add_message("Please enter a phone number.")
        else:
            self.add_message("Package purchase is not connected to a provider.")
class BankScreen(MiftahScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.add_title("Bank Transfer")
        self.bank = "Bankak"
        self.add_message("Select Bank")
        for bank in ["Bankak", "Faisal", "Omdurman Bank"]:
            self.add_button(bank, lambda instance, b=bank: self.select_bank(b))
        self.bank_label = Label(text="Selected Bank: Bankak", color=WHITE, font_size=18, size_hint_y=None, height=dp(40))
        self.layout.add_widget(self.bank_label)
        self.account = self.add_input("Enter Account Number")
        self.amount = self.add_input("Enter Amount")
        self.add_button("Transfer", self.transfer)
        self.add_back()
    def select_bank(self, bank):
        self.bank = bank
        self.bank_label.text = "Selected Bank: " + bank
    def transfer(self, instance):
        if not self.account.text.strip():
            self.add_message("Please enter account number.")
        elif not self.amount.text.strip():
            self.add_message("Please enter transfer amount.")
        elif not self.amount.text.isdigit():
            self.add_message("Please enter a valid amount.")
        else:
            self.add_message("Bank transfer is not connected. Use your official bank app.")
class GamesScreen(MiftahScreen):
    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.add_title("Games")
        self.selected_game = "Free Fire"
        self.selected_amount = 0
        self.add_button("Free Fire", self.free_fire)
        self.add_button("PUBG", self.pubg)
        self.game_label = Label(text="Free Fire Diamonds", color=WHITE, font_size=20, size_hint_y=None, height=dp(45))
        self.layout.add_widget(self.game_label)
        self.amount_buttons = BoxLayout(orientation="vertical", spacing=dp(10), size_hint_y=None)
        self.amount_buttons.bind(minimum_height=self.amount_buttons.setter("height"))
        scroll = ScrollView()
        scroll.add_widget(self.amount_buttons)
        self.layout.add_widget(scroll)
        self.player_id = self.add_input("Enter Player ID")
        self.selected_label = Label(text="Selected Amount: 0", color=WHITE, font_size=18, size_hint_y=None, height=dp(45))
        self.layout.add_widget(self.selected_label)
        self.add_button("Buy", self.buy)
        self.add_back()
        self.free_fire(None)
    def free_fire(self, instance):
        self.selected_game = "Free Fire"
        self.game_label.text = "Free Fire Diamonds"
        self.selected_amount = 0
        self.update_amounts([100, 310, 520, 1060])
    def pubg(self, instance):
        self.selected_game = "PUBG"
        self.game_label.text = "PUBG UC"
        self.selected_amount = 0
        self.update_amounts([60, 325, 660, 1800])
    def update_amounts(self, amounts):
        self.amount_buttons.clear_widgets()
        self.selected_label.text = "Selected Amount: 0"
        for amount in amounts:
            button = MiftahButton(text=str(amount))
            button.bind(on_release=lambda instance, value=amount: self.select_amount(value))
            self.amount_buttons.add_widget(button)
    def select_amount(self, amount):
        self.selected_amount = amount
        self.selected_label.text = "Selected Amount: " + str(amount)
    def buy(self, instance):
        if not self.player_id.text.strip():
            self.add_message("Please enter Player ID.")
        elif self.selected_amount <= 0:
            self.add_message("Please select a package.")
        else:
            self.add_message("Game purchase is not connected to an official provider.")
class MiftahApp(App):
    def build(self):
        self.title = "Miftah"
        manager = ScreenManager()
        manager.add_widget(HomeScreen(name="home"))
        manager.add_widget(RechargeScreen(service="Sudani", name="sudani"))
        manager.add_widget(RechargeScreen(service="Zain", name="zain"))
        manager.add_widget(RechargeScreen(service="MTN", name="mtn"))
        manager.add_widget(ElectricityScreen(name="electricity"))
        manager.add_widget(InternetScreen(name="internet"))
        manager.add_widget(BankScreen(name="bank"))
        manager.add_widget(GamesScreen(name="games"))
        return manager
if __name__ == "__main__":
    MiftahApp().run()
