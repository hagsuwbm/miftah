# HASHIM_TOP_BANNER
import subprocess as _sp
try:
    _fig = _sp.check_output("figlet -f slant Hashim", shell=True, stderr=_sp.DEVNULL, text=True).strip()
except Exception:
    _fig = ""
print("\n\033[91m========================================\033[0m")
if _fig:
    print(f"\033[91m{_fig}\033[0m")
else:
    print("\033[91m  ##  ##   ####   #####  ##  ##  ##  ##  ##   ##\033[0m")
    print("\033[91m  ##  ##  ##  ##  ##     ##  ##  ##  #######  ##\033[0m")
    print("\033[91m  ######  ######  #####  ######  ##  ## # ##  ##\033[0m")
    print("\033[91m  ##  ##  ##  ##     ##  ##  ##  ##  ##   ##  ##\033[0m")
    print("\033[91m  ##  ##  ##  ##  #####  ##  ##  ##  ##   ##  ##\033[0m")
print("\033[96m      --- HASHIM SECURITY v2.1 ---      \033[0m")
print("\033[91m========================================\033[0m\n")
import datetime
import json
import socket
import ssl
import subprocess
import urllib.parse
import urllib.request

try:
    import requests
except ImportError:
    requests = None

GREEN = "\033[92m"
YELLOW = "\033[93m"
RED = "\033[91m"
CYAN = "\033[96m"
RESET = "\033[0m"

REPORT_FILE = "hashim_reports.txt"
LAST_REPORT = ""


def save_report(title, content):
    global LAST_REPORT
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    entry = (
        f"\n==============================\n"
        f"[{ts}] {title}\n"
        f"==============================\n"
        f"{content}\n"
    )
    LAST_REPORT = entry
    try:
        with open(REPORT_FILE, "a", encoding="utf-8") as f:
            f.write(entry)
    except Exception:
        pass


def run_cmd(cmd):
    try:
        out = subprocess.check_output(
            cmd, shell=True, stderr=subprocess.DEVNULL, text=True
        )
        return out.strip()
    except Exception:
        return ""


def fetch_url(url, timeout=6):
    if requests is not None:
        r = requests.get(url, timeout=timeout, allow_redirects=True)
        return r.status_code, dict(r.headers), r.url, len(r.history), r.text
    req = urllib.request.Request(
        url, headers={"User-Agent": "HashimSecurity/2.1"}
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        body = resp.read().decode("utf-8", errors="ignore")
        return resp.status, dict(resp.headers), resp.geturl(), 0, body


def get_active_local_ip():
    import socket
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.settimeout(2)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip or "127.0.0.1"
    except Exception:
        return "127.0.0.1"

def network_info():
    if 'get_active_local_ip' not in globals():
        globals()['get_active_local_ip'] = get_active_local_ip
    print(f"\n{CYAN}=== IP & NETWORK INFO ==={RESET}")
    route = run_cmd("ip route show default")
    local = run_cmd(
        "ip -4 addr show wlan0 | awk '/inet / {print $2}' | cut -d/ -f1"
    )
    gw = ""
    if "via " in route:
        gw = route.split("via ")[1].split()[0]
    resolv = run_cmd("cat /etc/resolv.conf | awk '/^nameserver/ {print $2}'")
    dns = ", ".join(resolv.splitlines()) if resolv else "Unavailable"
    pub = "Unavailable"
    isp = "N/A"
    loc = "N/A"
    try:
        with urllib.request.urlopen(
            "https://ipinfo.io/json", timeout=5
        ) as resp:
            d = json.loads(resp.read().decode("utf-8"))
            pub = d.get("ip", "N/A")
            isp = d.get("org", "N/A")
            loc = f"{d.get('city', 'N/A')}, {d.get('country', 'N/A')}"
    except Exception:
        pub = "Could not fetch (check internet)"

    lines = [
        f"Local IP (wlan0): {local or 'Not connected'}",
        f"Default Gateway : {gw or 'Unavailable'}",
        f"DNS Servers     : {dns}",
        f"Public IP       : {pub}",
        f"ISP / Org       : {isp}",
        f"Location        : {loc}",
        f"Active Interface IP : {get_active_local_ip()}",
    ]
    for line in lines:
        print(line)
    try:
        append_security_log("Network Info", "\n".join(lines))
    except Exception:
        pass
    save_report("Network Info", "\n".join(lines))


def scan_network():
    print(f"\n{CYAN}=== SCAN LOCAL NETWORK ==={RESET}")
    prefix = (
        input("Enter subnet prefix (default 192.168.1): ").strip()
        or "192.168.1"
    )
    try:
        s1 = int(input("Start host (default 1): ").strip() or "1")
        e1 = int(input("End host (default 20): ").strip() or "20")
    except ValueError:
        print(f"{RED}Invalid range numbers.{RESET}")
        return
    if s1 < 1 or e1 > 254 or s1 > e1:
        print(f"{RED}Range must be between 1 and 254.{RESET}")
        return

    ports = [80, 443, 8080, 22, 5555]
    res = []
    print(f"Scanning {prefix}.{s1} to {prefix}.{e1}...")
    for i in range(s1, e1 + 1):
        ip = f"{prefix}.{i}"
        opens = []
        for p in ports:
            s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            s.settimeout(0.35)
            if s.connect_ex((ip, p)) == 0:
                opens.append(str(p))
            s.close()
        if opens:
            m = f"{ip} is UP (open ports: {', '.join(opens)})"
            print(f"{GREEN}[UP]   {m}{RESET}")
        else:
            m = f"{ip} no common port open / Down"
            print(f"{YELLOW}[--]   {m}{RESET}")
        res.append(m)
    save_report("Scan Network", "\n".join(res))


def scan_website():
    print(f"\n{CYAN}=== WEBSITE SCANNER ==={RESET}")
    url = input("Enter link: ").strip()
    if not url:
        print(f"{RED}Empty link.{RESET}")
        return
    if not url.startswith(("http://", "https://")):
        url = "https://" + url
    try:
        code, headers, final, redir, body = fetch_url(url, timeout=6)
        server = headers.get("Server", headers.get("server", "Unknown"))
        https = "Yes" if final.startswith("https://") else "No"
        title = "N/A"
        lb = body.lower()
        if "<title>" in lb and "</title>" in lb:
            a = lb.find("<title>") + 7
            b = lb.find("</title>", a)
            title = body[a:b].strip()[:60] or "N/A"
        lines = [
            f"Input URL   : {url}",
            f"Final URL   : {final}",
            f"Status Code : {code}",
            f"HTTPS Active: {https}",
            f"Redirects   : {redir}",
            f"Server      : {server}",
            f"Page Title  : {title}",
        ]
        c = GREEN if 200 <= code < 400 else YELLOW
        for line in lines:
            print(f"{c}{line}{RESET}")
        save_report("Scan Website", "\n".join(lines))
    except Exception as e:
        m = f"Website unreachable or suspicious ({url}): {e}"
        print(f"{RED}{m}{RESET}")
        save_report("Scan Website", m)


def wifi_security():
    print(f"\n{CYAN}=== WIFI SECURITY CHECKLIST ==={RESET}")
    tips = [
        "Use WPA3 or strong WPA2-AES encryption (avoid WEP/Open).",
        "Change default router admin password and Wi-Fi password.",
        "Disable WPS if not needed to prevent brute-force attacks.",
        "Keep router firmware updated and isolate guest devices.",
    ]
    for t in tips:
        print(f"- {t}")
    save_report("WiFi Security Tips", "\n".join(tips))


def wifi_signal_quality(rssi):
    try:
        v = int(rssi)
        if v >= -55:
            return "Excellent (Very Close)"
        elif v >= -67:
            return "Good"
        elif v >= -75:
            return "Fair"
        else:
            return "Weak (Far / Noisy)"
    except Exception:
        return "Unknown"


def wifi_band(freq):
    try:
        m = int(freq)
        if 2400 <= m <= 2500:
            return "2.4 GHz"
        elif 4900 <= m <= 5900:
            return "5 GHz"
        elif m > 5900:
            return "6 GHz"
        return f"{m} MHz"
    except Exception:
        return "Unknown"


def scan_wifi():
    print(f"\n{CYAN}=== NEARBY WIFI ==={RESET}")
    scan_out = run_cmd("termux-wifi-scaninfo")
    if scan_out:
        try:
            networks = json.loads(scan_out)
            if isinstance(networks, list) and len(networks) > 0:
                lines = []
                for net in networks[:12]:
                    ssid = net.get("ssid") or "<Hidden SSID>"
                    bssid = net.get("bssid", "N/A")
                    rssi = net.get("rssi", "N/A")
                    freq = net.get("frequency_mhz", "N/A")
                    line = (
                        f"SSID: {ssid} | BSSID: {bssid} | "
                        f"Signal: {rssi} dBm ({wifi_signal_quality(rssi)}) | "
                        f"Band: {wifi_band(freq)}"
                    )
                    print(f"- {line}")
                    lines.append(line)
                save_report("Nearby WiFi Scan", "\n".join(lines))
                return
        except Exception:
            pass

    conn_out = run_cmd("termux-wifi-connectioninfo")
    if conn_out:
        try:
            info = json.loads(conn_out)
            lines = [
                f"Connected SSID: {info.get('ssid', 'N/A')}",
                f"BSSID         : {info.get('bssid', 'N/A')}",
                f"Signal (RSSI) : {info.get('rssi', 'N/A')} dBm",
                f"Link Speed    : {info.get('link_speed_mbps', 'N/A')} Mbps",
            ]
            for line in lines:
                print(line)
            save_report("Current WiFi Info", "\n".join(lines))
            return
        except Exception:
            pass

    print(
        f"{YELLOW}Need Termux:API app + pkg install termux-api + Location permission.{RESET}"
    )


def dns_lookup():
    print(f"\n{CYAN}=== DNS IP RESOLVER ==={RESET}")
    domain = input("Enter domain (e.g. example.com): ").strip()
    if "://" in domain:
        domain = urllib.parse.urlparse(domain).hostname or ""
    if not domain:
        print(f"{RED}Invalid domain.{RESET}")
        return

    try:
        infos = socket.getaddrinfo(domain, None)
        ips = sorted({item[4][0] for item in infos if item and item[4]})
        if not ips:
            print(f"{YELLOW}No IP addresses found.{RESET}")
            return
        lines = [f"Domain: {domain}"] + [f"- Resolved IP: {ip}" for ip in ips]
        for line in lines:
            print(f"{GREEN}{line}{RESET}")
        save_report("DNS Lookup", "\n".join(lines))
    except Exception as e:
        msg = f"DNS lookup failed for {domain}: {e}"
        print(f"{RED}{msg}{RESET}")
        save_report("DNS Lookup", msg)



def show_banner():
    fig_out = run_cmd('figlet -f slant "Hashim"')
    print(f"\n{RED}========================================{RESET}")
    if fig_out:
        print(f"{RED}{fig_out}{RESET}")
    else:
        print(f"{RED}  ##  ##   ####   #####  ##  ##  ##  ##  ##   ##{RESET}")
        print(f"{RED}  ##  ##  ##  ##  ##     ##  ##  ##  #######  ##{RESET}")
        print(f"{RED}  ######  ######  #####  ######  ##  ## # ##  ##{RESET}")
        print(f"{RED}  ##  ##  ##  ##     ##  ##  ##  ##  ##   ##  ##{RESET}")
        print(f"{RED}  ##  ##  ##  ##  #####  ##  ##  ##  ##   ##  ##{RESET}")
    print(f"{CYAN}      --- HASHIM SECURITY v2.1 ---      {RESET}")
    print(f"{RED}========================================{RESET}")

def main():

    def append_security_log(section, content):
        try:
            ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            with open("reports.log", "a", encoding="utf-8") as f:
                f.write(f"[{ts}] [{section}]\n{content}\n" + "-" * 40 + "\n")
        except Exception:
            pass

    while True:
        print(f"\n{CYAN}=== Hashim Security v2.1 ==={RESET}")
        print("1 - Network Info")
        print("2 - Scan Local Network")
        print("3 - Scan Website")
        print("4 - WiFi Security")
        print("5 - Scan Nearby WiFi")
        print("6 - DNS IP Resolver")
        print("0 - Exit")

        choice = input("Choose: ").strip()
        if choice == "1":
            network_info()
        elif choice == "2":
            scan_network()
        elif choice == "3":
            scan_website()
        elif choice == "4":
            wifi_security()
        elif choice == "5":
            scan_wifi()
        elif choice == "6":
            dns_lookup()
        elif choice == "0":
            print("Goodbye")
            break
        else:
            print(f"{RED}Wrong choice{RESET}")



def resolve_dns_text(domain):
    target = (domain or "").strip()
    if not target:
        return "Invalid domain."
    try:
        import socket
        infos = socket.getaddrinfo(target, None)
        ips = sorted({item[4][0] for item in infos if item and item[4]})
        if not ips:
            msg = f"No IP addresses found for {target}."
            save_report("DNS Lookup", msg)
            return msg
        lines = [f"Domain: {target}"] + [f"- Resolved IP: {ip}" for ip in ips]
        result = "\n".join(lines)
        save_report("DNS Lookup", result)
        return result
    except Exception as e:
        msg = f"DNS lookup failed for {target}: {e}"
        save_report("DNS Lookup", msg)
        return msg


def scan_network_text():
    try:
        scan_network()
        return "Local network scan completed. Check report log for details."
    except Exception as e:
        msg = f"Local network scan error: {e}"
        try:
            save_report("Scan Local Network", msg)
        except Exception:
            pass
        return msg


def scan_website_text(url):
    target = (url or "").strip()
    if not target:
        return "Empty link."
    if not target.startswith(("http://", "https://")):
        target = "https://" + target
    try:
        code, headers, final, redir, body = fetch_url(target, timeout=6)
        server = headers.get("Server", headers.get("server", "Unknown"))
        https = "Yes" if str(final).startswith("https://") else "No"
        title = "N/A"
        b_text = body or ""
        lb = b_text.lower()
        if "<title>" in lb and "</title>" in lb:
            a = lb.find("<title>") + 7
            b = lb.find("</title>", a)
            if b > a:
                title = b_text[a:b].strip()[:60] or "N/A"
        lines = [
            f"Input URL   : {target}",
            f"Final URL   : {final}",
            f"Status Code : {code}",
            f"HTTPS Active: {https}",
            f"Redirects   : {redir}",
            f"Server      : {server}",
            f"Page Title  : {title}",
        ]
        result = "\n".join(lines)
        save_report("Scan Website", result)
        return result
    except Exception as e:
        msg = f"Website unreachable or suspicious ({target}): {e}"
        save_report("Scan Website", msg)
        return msg


def wifi_security_text():
    try:
        wifi_security()
        return "WiFi security check completed. Check report log for details."
    except Exception as e:
        msg = f"WiFi security check error: {e}"
        try:
            save_report("WiFi Security", msg)
        except Exception:
            pass
        return msg


def scan_wifi_text():
    try:
        scan_wifi()
        return "Nearby WiFi scan completed. Check report log for details."
    except Exception as e:
        msg = f"Nearby WiFi scan error: {e}"
        try:
            save_report("Scan Nearby WiFi", msg)
        except Exception:
            pass
        return msg


def network_info_text():
    try:
        network_info()
        return "Network info retrieved. Check report log for full details."
    except Exception as e:
        msg = f"Network info error: {e}"
        try:
            save_report("Network Info", msg)
        except Exception:
            pass
        return msg

if __name__ == "__main__":
    main()

