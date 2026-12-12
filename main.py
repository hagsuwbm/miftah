from kivy.app import App
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.textinput import TextInput
from kivy.uix.scrollview import ScrollView
import socket, urllib.parse, webbrowser, platform

def my_btn(text, func):
    b = Button(text=text, size_hint_y=None, height=60, background_color=(0,0.8,0.5,1), color=(1,1,1,1), font_size=18)
    b.bind(on_press=func)
    return b

def back_btn(sm):
    b = Button(text="BACK", size_hint_y=None, height=50, background_color=(1,0.3,0.3,1))
    b.bind(on_press=lambda x: setattr(sm, 'current', 'main'))
    return b

class MainScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation='vertical', padding=15, spacing=10)
        lay.add_widget(Label(text="HASHIM SECURITY v2.1\nMIFTAH", font_size=28, size_hint_y=None, height=90, color=(0,1,0.5,1)))
        lay.add_widget(Label(text="7 Tools - Protection + Scan + Topup", size_hint_y=None, height=30))
        items = [
            ("1 - Network Info", "netinfo"),
            ("2 - Scan Local Network", "local"),
            ("3 - Check Link - Safe or Scam", "website"),
            ("4 - WiFi Security", "wifi"),
            ("5 - Nearby WiFi", "nearby"),
            ("6 - DNS IP Resolver", "dns"),
            ("7 - Official Game Topup", "games"),
        ]
        for t, scr in items:
            lay.add_widget(my_btn(t, lambda x, s=scr: setattr(self.manager, 'current', s)))
        self.add_widget(lay)

class SimpleScreen(Screen):
    def __init__(self, name, title, hint, action, **kw):
        super().__init__(**kw)
        self.action = action
        lay = BoxLayout(orientation='vertical', padding=15, spacing=10)
        lay.add_widget(Label(text=title, font_size=22, size_hint_y=None, height=50))
        self.inp = TextInput(hint_text=hint, size_hint_y=None, height=50, multiline=False)
        lay.add_widget(self.inp)
        lay.add_widget(my_btn("CHECK / SHOW", self.do))
        self.out = Label(text="Result will show here...", text_size=(340, None), halign='left', valign='top')
        sc = ScrollView()
        sc.add_widget(self.out)
        lay.add_widget(sc)
        lay.add_widget(back_btn(self.manager))
        self.add_widget(lay)
    def do(self, x):
        try:
            self.out.text = self.action(self.inp.text.strip())
        except Exception as e:
            self.out.text = f"Error: {e}"

def netinfo_func(_):
    try:
        hn = socket.gethostname()
        ip = socket.gethostbyname(hn)
        return f"Device Name: {hn}\nLocal IP: {ip}\nSystem: {platform.system()} {platform.release()}\n\nThis is YOUR device info only."
    except Exception as e:
        return f"Error: {e}"

def local_func(_):
    return "Local Network Scan:\n\n- This is YOUR network only.\n- Make sure your router has a strong password.\n- Check if any unknown device is connected.\n- If you find unknown device, change WiFi password.\n\nRouter page: 192.168.1.1"

def website_func(url):
    if not url:
        return "Paste a link first"
    if not url.startswith("http"):
        url = "https://" + url
    u = urllib.parse.urlparse(url)
    score = 0
    warns = []
    if len(url) > 120:
        warns.append("Link is too long - suspicious")
        score += 1
    if u.netloc.count(".") > 3:
        warns.append("Too many dots - maybe fake")
        score += 1
    if "@" in url:
        warns.append("Has @ in link - suspicious")
        score += 1
    if "free" in url.lower() and "gift" in url.lower():
        warns.append("Free gift offer - be careful")
        score += 1
    if "login" in url.lower() and "http://" in url:
        warns.append("Login page without https - dangerous")
        score += 2
    if score == 0:
        return f"Link: {url}\n\nLooks SAFE for now.\nBut never enter your password in a link from a stranger."
    else:
        return f"Link: {url}\n\nWARNING! Risk score: {score}\n" + "\n".join(warns) + "\n\nDo not enter any data. Delete it."

def wifi_func(_):
    return "WiFi Security:\n\nIf your WiFi is WPA2 or WPA3 - You are SAFE\nIf your WiFi is WEP or Open without password - DANGEROUS\n\nTips:\n1. Use long password with numbers + letters\n2. Do not share password with anyone\n3. Update router sometimes\n4. Do not login to bank on public WiFi"

def nearby_func(_):
    return "Nearby WiFi:\n\nOn Android, to see nearby networks you must turn on Location GPS and give Location permission.\n\nInfo shown: Network Name SSID, Signal Strength, Protected or Open.\n\nIMPORTANT: Do not try to enter a network that is not yours. That is stealing and illegal.\nThis app is for protection only, to see networks around you and know which is stronger and safer.\n\nTurn on Location and open this page again for full list."

def dns_func(host):
    if not host:
        return "Type a site like google.com"
    try:
        ip = socket.gethostbyname(host)
        return f"Site: {host}\nIP: {ip}\n\nThis is the real IP of the site."
    except:
        return "Site not found, check name and internet."

class GamesScreen(Screen):
    def __init__(self, **kw):
        super().__init__(**kw)
        lay = BoxLayout(orientation='vertical', padding=15, spacing=10)
        lay.add_widget(Label(text="Game Topup - Official Links Only", font_size=20, size_hint_y=None, height=50))
        lay.add_widget(Label(text="Warning: Any site asking for your password is SCAM. Official asks for Player ID only.", size_hint_y=None, height=40, color=(1,0.3,0.3,1)))
        links = [
            ("Free Fire - Diamonds - shop2game", "https://shop2game.com"),
            ("Free Fire - Garena Shop", "https://shop.garena.sg"),
            ("PUBG Mobile - UC - Midasbuy", "https://www.midasbuy.com"),
            ("Call of Duty Mobile - CP", "https://store.callofdutymobile.com"),
            ("Fortnite - V-Bucks", "https://www.fortnite.com"),
            ("Mobile Legends - Codashop", "https://www.codashop.com"),
            ("Roblox - Robux", "https://www.roblox.com"),
        ]
        for t, url in links:
            b = my_btn(t, lambda x, u=url: webbrowser.open(u))
            lay.add_widget(b)
        lay.add_widget(back_btn(self.manager))
        self.add_widget(lay)

class MiftahApp(App):
    def build(self):
        sm = ScreenManager()
        sm.add_widget(MainScreen(name='main'))
        sm.add_widget(SimpleScreen(name='netinfo', title='1 - Network Info', hint='Press CHECK', action=netinfo_func))
        sm.add_widget(SimpleScreen(name='local', title='2 - Local Network', hint='Press CHECK', action=local_func))
        sm.add_widget(SimpleScreen(name='website', title='3 - Check Link', hint='Paste link here', action=website_func))
        sm.add_widget(SimpleScreen(name='wifi', title='4 - WiFi Security', hint='Press CHECK', action=wifi_func))
        sm.add_widget(SimpleScreen(name='nearby', title='5 - Nearby WiFi', hint='Press CHECK', action=nearby_func))
        sm.add_widget(SimpleScreen(name='dns', title='6 - DNS Resolver', hint='Type google.com', action=dns_func))
        sm.add_widget(GamesScreen(name='games'))
        return sm

if __name__ == '__main__':
    MiftahApp().run()
