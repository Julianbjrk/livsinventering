# Installera triage-kedjan (Fas 7, steg 3)

Mallarna i den här mappen är kedjan som körs i praktiken hos den som byggde skillen – generaliserad med platshållare `{{SÅ_HÄR}}`. Installationen gör tre saker: skapar infrastrukturen (statusblad, Todoist-projekt, Drive-mapp), fyller platshållarna, och skapar de schemalagda uppgifterna. Allt godkänns med chips; ingenting skapas på eget initiativ.

Ordningen är viktig: infrastrukturen först (den ger id:n), sedan platshållarna (de behöver id:na), sist uppgifterna (prompterna måste vara kompletta innan de schemaläggs).

## Steg A – Infrastruktur

Kontrollera först vad som finns (`Google_Drive search_files`, `Todoist find-projects`, `list_triggers`). Finns en del redan: återanvänd, skapa inte parallellt.

1. **Statusblad** (Google Sheet, i Livsinventering-mappen eller där personen samlar sina saker) med tre flikar:
   - `Blad1`: rad 1 = `källa | id | tråd/chatt | senaste_meddelande_tid | först_sedd | senast_sedd | kategori | status`; J1 = `senaste_dagkörning`, J2 = `senaste_timkörning`, J3 = `senaste_veckokontroll`, J4 = `senaste_pengakoll` (K-kolumnen tom); rad 2: A = partnerchattens alias (t.ex. `Telegram-<namn>`), B = Beeper chatID.
   - `Överlämning`: rad 1 = `id | skapad | från | till | typ | villkor | åtgärder | godkänd_av | referens | status | stängd | utfall`.
   - `Pengaläget`: rad 1 = `id | mottagare | belopp | förfall | konto | status | källa | todoist_id | uppdaterad | av` i A–J; L1 = `nyckel`, M1 = `värde`, N1 = `uppdaterad`. Fyll L2 och nedåt med nycklarna `senaste_utdrag_<konto>`, `saldo_<konto>`, `reserverat_<konto>`, `nästa_fasta_<konto>` per konto, tomma värden.
   - Förifyll Pengaläget med registrets rader av typen kredit, lån, abonnemang och förfallande avgifter som KOMMANDE (nästa förfall, belopp, konto) – registret vet redan detta.
2. **Todoist**: projekt `Inkorgstriage` med sektionerna `<Partner>`, `Idag`, `Denna vecka`, `Senare`; etiketten `triage` och etiketten `<partner>` (gemener). Fråga om det finns en delad inköpslista och om det finns projekt som ska vara läs-endast (ett budgetprojekt, ett jobbprojekt).
3. **Drive-mapp** `Kontoutdrag` (under Livsinventering). Bestäm namnkonvention: `<YYYY-MM-DD>_<Kontoalias>.csv`. Be personen exportera ett utdrag per konto nu, så att CSV-formatet kan läsas av och skrivas in i `{{CSV_FORMAT}}` (kolumner, datumformat, decimaltecken, BOM, hur reserverade belopp ser ut). Utan en verklig fil går formatet inte att veta.
4. **Beeper** (om personen vill att kedjan läser privata chattar): kontrollera att Beeper-verktygen finns (`ToolSearch "beeper"`); notera verktygsprefixet (`mcp__remote-devices__beeper__*` eller annat) för `{{BEEPER_VERKTYG}}`. Hämta chatID för partnern och de viktiga chattarna med `search_chats`. Finns inte Beeper: kedjan körs med Gmail + kalender + Todoist; `{{BEEPER_VERKTYG}}` lämnas tom och stegen som rör chattar markeras "hoppas över (ingen Beeper)" i prompterna.
5. **Kalendrar**: `list_calendars`. Bestäm MY_CAL (personens primära) och eventuella extra (barn, jobb, partnerns delade). Föreslå – inte skapa – en egen kalender för barnen om det finns barn och ingen sådan kalender; chip.

## Steg B – Platshållare

Samla värdena med chips där det är ett val och tyst från verktygen där det är ett id. Lista över platshållare och var värdet kommer ifrån:

| Platshållare | Källa |
|---|---|
| `{{NAMN}}`, `{{PARTNER}}` | intervjun / profil |
| `{{PERSONER}}` | intervjun: användare, partner, barn, husdjur, föräldrar med de namn och alias som förekommer i chattarna; 3–8 rader |
| `{{HUSHÅLLSRUTIN}}` | chips: finns en veckorutin för hämtning/djur? Beskriv dag för dag, eller "ingen fast rutin" |
| `{{BETRODDA_BARNPASSARE}}` | chips (multiSelect) ur PERSONER; "inga" om inga barn |
| `{{BETRODDA_AVSÄNDARE}}` | partnern (alltid) + ev. föräldrar/svärföräldrar som får bekräfta logistik |
| `{{ARBETE}}` | intervjun: arbetstider, om arbetskalender finns, vad som är krock; "ej relevant" om inget |
| `{{MY_CAL}}`, `{{EXTRA_KALENDRAR}}`, `{{JOBB_CAL}}` | `list_calendars` + chips |
| `{{MÅLKALENDER_REGEL}}` | härledd ur kalendrarna |
| `{{VIKTIGA_CHATTAR}}`, `{{PARTNER_CHATID}}`, `{{PARTNER_NÄTVERK}}`, `{{PARTNERCHATT_ALIAS}}`, `{{BEEPER_IDS}}`, `{{CHATTNYCKELORD}}` | Beeper `search_chats` + chips |
| `{{KÄNSLIGA_KANALER}}` | chips: gruppchattar där ett felaktigt meddelande är pinsamt (förskola, jobb, familjegrupp) |
| `{{SHEET_ID}}` | steg A1 |
| `{{TODOIST_INKORG}}`, `{{TODOIST_SEKTIONER}}`, `{{TODOIST_DELADE}}`, `{{TODOIST_LÄSBARA}}`, `{{TODOIST_UNDANTAG}}`, `{{PARTNER_ETIKETT}}` | steg A2 |
| `{{FAKTURASTÄLLARE}}` | registret: varje aktör med kanal (mejl-avsändare, Kivra, app), bankgiro, vanligt belopp, dag, konto |
| `{{FAKTURASÖKNING}}` | härledd: `from:<domän>` för varje fakturaställare som mejlar |
| `{{ALLA_MEJLADRESSER}}` | intervjun/Gmail: alla adresser personen tar emot på |
| `{{KONTOUTDRAG_MAPP}}`, `{{CSV_NAMNMÖNSTER}}`, `{{CSV_FORMAT}}` | steg A3 |
| `{{KONTON}}`, `{{KONTON_KORT}}` | registret (domän Bank): alias, vad kontot är, gemensamt eller eget |
| `{{KÄNDA_MOTTAGARE}}` | registret + första CSV:n: banktext → vad det är, belopp, dag, konto; interna överföringar; "ignorera"-poster |
| `{{ÅTERKOMMANDE_KONTROLLER}}` | registret: krediter/betalningar som aldrig får missas, planerade överföringar |
| `{{OKÄND_GRÄNS}}`, `{{GEMENSAM_GRÄNS}}` | chips: förslag 150 kr respektive 3 000 kr |
| `{{BUDGET_LÄNK}}`, `{{BUDGET_STRUKTUR}}` | finns en budgettabell? annars "ingen budgettabell; hoppa över E" |
| `{{REGISTER_LÄNK}}` | Fas 5 |
| `{{SKYDDADE_HÄNDELSER}}` | händelser andra automationer äger (t.ex. "[jobbfoto]"); "inga" annars |
| `{{HORISONTKONTROLLER}}` | chips: terminsslut för barnschema, årsskiften; "inga" annars |
| `{{FÄRGSCHEMA}}` | förslaget i mallen, eller personens eget |
| `{{SKRÄPREGLER}}` | chips: avsändare som alltid är skräp |
| `{{VECKA_TID}}`, `{{DAG_TID}}`, `{{MORGON_TID}}`, `{{MORGON_KLAR}}`, `{{PENGAKOLL_TID}}` | chips; förslag: mån 04:31 · dagligen 15:45 · vardagar 06:19 (klar 06:30) · mån 05:50 |
| `{{GEMENSAM_KONTEXT}}` | hela `gemensam-kontext.md` med platshållarna fyllda – klistras in ordagrant i timme/dag/vecka |

Avsnitt som inte gäller (inga barn, ingen Beeper, ingen budget) skrivs som "ej relevant" – ta inte bort rubriken, så att prompterna förblir identiska i struktur.

## Steg C – Skriv prompterna

Skriv värdena till en JSON-fil (`varden.json`, en nyckel per platshållare utan klammerparenteser) och kör `python -I scripts/fyll_mallar.py --mallar assets/triage --varden varden.json --ut <mapp>`. Skriptet fyller `gemensam-kontext.md` först, sätter in den i de tre kedjeprompterna, skriver de fem färdiga prompterna och listar varje ofylld platshållare per fil (exitkod 1 om någon saknas). Kör tills exitkoden är 0 – en prompt med `{{` kvar schemaläggs aldrig.

Spara varje färdig prompt som projektdokument `claude/triage-prompter/<nivå>.md` (finns en redan: skriv `<nivå>-v<N>.md` bredvid, skriv aldrig över) – det är källan som personen senare redigerar – och visa personen en sammanfattning: vilka rättigheter varje nivå har, vad den aldrig gör, och vilka chips som kommer. Be om "Kör" per nivå.

Verifiera varje id i verkligheten innan något schemaläggs: en `get_values` mot SHEET_ID och varje flik, en `find-tasks` mot varje Todoist-projekt, en `list_events` mot varje kalender, en `search_files` mot Kontoutdrag-mappen, ett Beeper-anrop mot partnerchatten. Ett id som inte svarar → stanna, visa vilket, rätta, kör kontrollen igen.

## Steg D – Schemalägg

`create_trigger` per nivå, i ordningen TIMME, DAG, MORGON, PENGAKOLL, VECKA (så att den veckovisa granskningen har något att granska). Varje med:

- `name` = nivåns visningsnamn ("Timkoll", "Daglig triage", "Veckokontroll", "Morgonbrief", "Pengakoll").
- `prompt` = den färdiga prompten, ordagrant.
- `cron_expression` med `CRON_TZ=Europe/Stockholm`: Timkoll `0 7-22 * * *` (servern jittrar minuten); de övriga på valda tider med jittrad minut enligt verktygets regel.
- `requires_local_device: true` när Beeper används (den kör på personens dator); annars utelämnat.
- `notifications: {push: true}`.
- `initiation: human_request`.

Säg efter varje uppgift vilken godkännandeinställning den fick. Uppgifter med chips (DAG, MORGON) fungerar bäst om de får gå vidare utan att vänta på godkännande per åtgärd; nämn att personen kan ändra det i uppgiftens inställningar.

## Steg E – Första veckan

Lägg en `send_later` eller en Todoist-uppgift "Utvärdera triage-kedjan" 7 dagar fram med beskrivningen: läs VECKA:s första rapport, avsnittet "Kedjans kvalitet", och justera prompterna. Säg till personen att de första körningarna brukar hitta tre till fem saker som måste justeras (en kalender som saknades, en avsändare som alltid är skräp, en gräns som var för låg) och att det är så kedjan ska trimmas – inte ett tecken på att den inte fungerar.
