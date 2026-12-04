# Local TCP Honeypot (vsFTPd Banner)

Prosty lokalny honeypot napisany w czystym Pythonie (`socket`, `datetime`). Nasłuchuje na zadanym hoście i porcie, wysyła fałszywy baner usługi FTP (`220 (vsFTPd 2.3.4)`), odbiera wysłane przez klienta dane i zapisuje zdarzenia ze znacznikiem czasu do pliku `honeypot.log`.

## Funkcje
- Nasłuchiwanie na `127.0.0.1:2121` z ustawieniem `SO_REUSEADDR` (szybki restart po `Ctrl + C`).
- Obsługa kolejnych połączeń w pętli `while True`.
- Wysyłanie fałszywego banera powitalnego (`220 (vsFTPd 2.3.4)`).
- Odbieranie przesłanych komend/danych i logowanie ich wraz z datą, godziną oraz adresem źródłowym do `honeypot.log`.

## Uruchomienie i test lokalny
1. Uruchom honeypot:
   ```bash
   python3 main.py
   ```
2. W drugim terminalu połącz się lokalnie (np. przez `nc` lub własny banner grabber):
   ```bash
   nc 127.0.0.1 2121
   ```
3. Wyślij przykładową komendę (np. `USER admin`) i sprawdź logi:
   ```bash
   cat honeypot.log
   ```

## Uwagi i ograniczenia
- Narzędzie służy wyłącznie do nauki i testów w środowisku lokalnym (`127.0.0.1`).
- Brak limitu czasu (`timeout`) na gnieździe klienta — zawieszone połączenie bez wysłania danych może chwilowo zablokować iterację pętli.
- Brak pełnej emulacji protokołu FTP ani obsługi wielu połączeń współbieżnych.
