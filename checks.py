import socket 
import ssl
import time
import urllib.request
import urllib.error

def check_dns(domain):
    try:
        ip = socket.gethostbyname(domain)
        return True, ip
    except socket.gaierror as e:
        return False, str(e)
    except UnicodeError as e:
        return False, f"invalid domain: {e}"
    
def check_tcp(host, port=443, timeout=5):
    start = time.perf_counter()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            ms = (time.perf_counter() - start) * 1000
            return True, f"{ms:.0f}ms"
    except OSError as e:
        return False, str(e)
    
def check_http(domain, port=443, timeout=10):
    eschema = "https" if port == 443 else "http"
    url = f"{eschema}://{domain}"
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(url, timeout=timeout) as r:
            ms = (time.perf_counter() - start) * 1000
            return r.status < 400, f"HTTP {r.status} ({ms:.0f}ms)"
    except urllib.error.HTTPError as e:
        return e.code < 500, f"HTTP {e.code}"
    except Exception as e:
        return False, str(e)
    
def on_internet():
    ok, _ = check_tcp("1.1.1.1", 53, timeout=3)
    return ok 