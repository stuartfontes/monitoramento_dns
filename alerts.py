import socket, time 

def check_dns(domain):

    try: 
        ip = socket.gethostbyname(domain)
        return True, ip 
    except socket.gaierror as e:
        return False, str(e)
    
def check_tcp(host, port=443, timeout=5):
    inicio = time.perf_counter()
    try:
        with socket.create_connection((host, port), timeout=timeout):
            ms = (time.perf_counter() - inicio) * 1000
            return True, f"{ms:.0f}ms"
    except OSError as e:
        return False, str(e)