from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput


class HashimApp(App):
    def build(self):
        self.title = "Hashim Security v2.1"
        root = BoxLayout(orientation="vertical", padding=10, spacing=10)
        root.add_widget(Label(text="=== Hashim Security v2.1 ===", font_size=22, size_hint_y=0.1))
        self.output = TextInput(
            text="Welcome to Hashim Security\nChoose an option...",
            readonly=True,
            size_hint_y=0.6,
        )
        root.add_widget(self.output)
        self.input_box = TextInput(
            hint_text="Enter IP / Website / Domain here",
            multiline=False,
            size_hint_y=0.1,
        )
        root.add_widget(self.input_box)
        btns = [
            ("1 - Network Info", self.do_network),
            ("2 - Scan Local Network", self.do_scan_local),
            ("3 - Scan Website", self.do_scan_web),
            ("4 - WiFi Security", self.do_wifi),
            ("5 - Scan Nearby WiFi", self.do_nearby),
            ("6 - DNS IP Resolver", self.do_dns),
        ]
        for text, func in btns:
            b = Button(text=text, size_hint_y=0.08)
            b.bind(on_press=func)
            root.add_widget(b)
        return root

    def show(self, txt):
        self.output.text += "\n" + txt

    def do_network(self, x):
        try:
            import main as m
            if hasattr(m, "network_info_text"):
                self.show(str(m.network_info_text()))
            elif hasattr(m, "network_info"):
                m.network_info()
                self.show("Network info executed.")
            else:
                self.show("Network info not found in main.py")
        except Exception as e:
            self.show(f"Error: {e}")
    def do_scan_local(self, x):
        try:
            import main as m
            if hasattr(m, "scan_network_text"):
                self.show(str(m.scan_network_text()))
            else:
                self.show("Scan Local Network: helper not found")
        except Exception as e:
            self.show(f"Error: {e}")

    def do_scan_web(self, x):
        try:
            import main as m
            target = self.input_box.text.strip()
            if hasattr(m, "scan_website_text"):
                self.show(str(m.scan_website_text(target)))
            else:
                self.show(f"Scan Website: {target}")
        except Exception as e:
            self.show(f"Error: {e}")

    def do_wifi(self, x):
        try:
            import main as m
            if hasattr(m, "wifi_security_text"):
                self.show(str(m.wifi_security_text()))
            else:
                self.show("WiFi Security check...")
        except Exception as e:
            self.show(f"Error: {e}")

    def do_nearby(self, x):
        try:
            import main as m
            if hasattr(m, "scan_wifi_text"):
                self.show(str(m.scan_wifi_text()))
            else:
                self.show("Scan Nearby WiFi...")
        except Exception as e:
            self.show(f"Error: {e}")

    def do_dns(self, x):
        try:
            import main as m
            query = self.input_box.text.strip()
            if hasattr(m, "resolve_dns_text"):
                self.show(str(m.resolve_dns_text(query)))
            else:
                self.show(f"DNS Resolver for: {query}")
        except Exception as e:
            self.show(f"Error: {e}")

if __name__ == "__main__":
    HashimApp().run()
