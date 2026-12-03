# Gig sources catalogue

Checked 2026-12-03. "Auto" = pulled by `tools/gig_scan.py` (public feed or page, no login). "Ręcznie" = needs a browser/account; the skill only lists it. Fees are the platform's published figures found on that date; they change, verify before relying on them.

| Źródło | Typ | Dostęp | Dla profilu | Uwagi |
|---|---|---|---|---|
| freelancermap.com / .de | Projekty IT od firm i pośredników | Auto (HTML, filtr remote 100%) | **Wysoki** | Najlepsze dopasowanie (AI agents, LangGraph, MCP, architekt). Wiele projektów DACH wymaga niemieckiego (B2) - odrzucane; polskie/angielskie zdarzają się rzadko. Daty w ogłoszeniach, są dni stawek. |
| Netguru, Monterail (Workable API) | Polskie software house'y szukają freelancerów B2B | Auto | **Wysoki** | Zwykle pełny etat i 2-12 mies.; stawki podane (np. 38-44 EUR/h senior Python). Dodaj kolejne konta Workable w `src_workable`. |
| Hacker News "Who is hiring" | Firmy, często kontrakty i part-time | Auto (Algolia API) | Średni | Wątek wychodzi 1. dnia miesiąca; filtr contract/freelance + remote. Uwaga na wymagania stref czasowych USA. |
| Himalayas, Remotive, WeWorkRemotely, Working Nomads, Jobicy, RemoteOK | Tablice zdalne z polem typu umowy | Auto (API/RSS) | Niski-średni | Mało kontraktów, dużo ofert "US only". Filtr geo odrzuca większość. |
| Useme (useme.com) | Polski marketplace małych zleceń, escrow, rozliczenia bez firmy | Auto (HTML, EN) | Niski | W kategorii IT ok. 1 pasujące ogłoszenie na 2-3 tygodnie, 13-57 ofert na zlecenie; lista pokazuje stare ogłoszenia, data tylko na stronie szczegółów. Prowizja zleceniodawcy według bloga Useme: 9,8% netto (min 19, max 249 zł), starsze materiały podają 7,8% - sprawdź cennik. |
| Freelancer.com | Klienci wystawiają problemy z budżetem | Auto (API) | Niski | Bardzo tani i zatłoczony (100-380 ofert na dobre zlecenie, budżety 250-750 USD). Przydatny do szukania *problemów*, nie do zarabiania. |
| Upwork | Największy rynek; mnóstwo zleceń AI-agent/RAG/n8n | Ręcznie (brak publicznego API/RSS; blokuje boty) | Średni | Opłata 0-15% wg Upwork (zależna od kontraktu), Connects ok. 0,15 USD za sztukę, zwykle 6-16 na ofertę. Zapisane wyszukiwanie: "FastAPI", "AI agent", "MCP", "RAG", filtr: hourly, Expert, client spent $5k+. Nowe konto = trudny start (brak opinii). |
| Contra | Profil + ofertowanie, 0% prowizji od freelancera | Ręcznie | Średni | Sam deklaruje 0% prowizji (płatny Contra Pro). Mało zleceń; profil budujesz w godzinę z CV. |
| Malt | Marketplace EU (FR/DE/ES/NL), profil freelancera | Ręcznie | Średni | Oficjalny help center podaje 5% opłaty dla freelancera, inne źródła 10%/5%; sprawdź w panelu. Potrzebna działalność gospodarcza, profil z wideo-weryfikacją. |
| Toptal, Lemon.io, Arc.dev, Gun.io, Turing, Braintrust | Wyselekcjonowane sieci freelancerów (screening) | Ręcznie, jednorazowa aplikacja | Średni-wysoki (długoterminowo) | Raz zdane screeningi dają przepływ ofert bez budowania portfolio. Lemon.io: Europa + LatAm, dopasowanie w 24-48 h wg ich strony; stawki Python/FastAPI wg Lemon.io ok. 40-65 USD/h. Deklarowane wskaźniki akceptacji są marketingowe. |
| A.Team, 10Clouds, STX Next, Software Mansion, Boldare | Software house'y, które mogą mieć pulę freelancerów | Ręcznie (niezweryfikowane: sprawdź, czy mają stronę dla freelancerów) | Do sprawdzenia | A.Team pojawił się jako zleceniodawca w feedzie WeWorkRemotely. Dodaj do `src_workable`, jeśli używają Workable. |
| Pracuj.pl, justjoin.it, NoFluffJobs, Bulldogjob, Solid.Jobs (filtr B2B, zdalnie) | Oferty B2B, część na 3-6 mies. | Auto przez `/scrape` | Średni | Stałe projekty, ale filtr "B2B + 3-6 miesięcy" potrafi wyłowić kontrakty (np. 105,80 zł/h, 3-6 mies. w ogłoszeniu RITS). Nowelizacja od 8.07.2026: PIP może decyzją administracyjną uznać B2B za etat - ważne przy kontraktach pod kierunkiem. |
| Reddit r/forhire, r/hiring, r/PythonJobs | Ogłoszenia zleceniodawców | Ręcznie (publiczne JSON/RSS zwracają 403/429) | Niski-średni | Wymagany format [HIRING], zakaz linków do job boardów; dużo spamu i niskich budżetów. |
| LinkedIn posts / grupy Facebook "Zlecenia IT" | Zlecenia z polecenia, małe firmy | Ręcznie | Średni | Nie sprawdzone automatycznie; ogłoszenia często bez daty/budżetu. |

## Co działa najlepiej bez budowania portfolio

1. **Pule freelancerów software house'ów** (Netguru, Monterail) i **freelancermap**: jedno CV, brak publicznego profilu, stawki 35-45 EUR/h widoczne od razu.
2. **Sieci z screeningiem** (Lemon.io, Arc, Toptal): jednorazowy proces, potem oferty przychodzą same.
3. **Zapisane wyszukiwania + alerty** na Upwork/Contra/freelancermap: 10 minut konfiguracji, dziennie 2 minuty przeglądu.
4. **Bezpośrednie wiadomości do osób z udokumentowanym problemem** (krok 3 skilla): zero kosztu, ale wymaga 3-zdaniowej, konkretnej wiadomości.

## Reguły szacowania stawki (B2B, PL)

Stawka minimalna = (koszty miesięczne + ZUS + podatek + urlop/choroba) / ~120 rozliczalnych godzin. Dla krótkich zleceń dodaj narzut 15-25% za brak ciągłości. Przykładowe jawne stawki znalezione 2026-12: Netguru 38-44 EUR/h (senior Python), do 41 EUR/h (fullstack, 3 mies.), Pracuj.pl 120-175 zł/h, 7N (B2B, zdalnie) 46-54 USD/h. To pojedyncze ogłoszenia, nie średnie rynkowe.
