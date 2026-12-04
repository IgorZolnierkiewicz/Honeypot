import socket
from datetime import datetime
HOST="127.0.0.1"
PORT=2121

def loguj(wpis):
    czas=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    linia=f"[{czas}] {wpis}"
    print(linia)
    with open("honeypot.log", "a", encoding="utf-8") as f:
        f.write(linia   +"\n")

s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
s.setsockopt(socket.SOL_SOCKET,socket.SO_REUSEADDR, 1)
s.bind((HOST, PORT))
s.listen(5)
loguj(f"[*] Honeyput uruchumiony, nasluchuje na {HOST}:{PORT}")

try:
    while True:
        klient_socket, adres=s.accept()
        loguj(f"[!] Ktos sie polaczyl! Adres : {adres[0]}:{adres[1]}")
        klient_socket.sendall(b"220 (vsFTPd 2.3.4)\r\n")
        dane=klient_socket.recv(1024)
        if dane:
            tekst=dane.decode("utf-8", errors="ignore").strip()
            loguj(f"[>] Odebrano od {adres[0]}:{tekst}")
        klient_socket.close()
except KeyboardInterrupt:
    print("\n[*] Zamykanie honeypota...")
finally:
    s.close()