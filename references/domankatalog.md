# Domänkatalog – källor, läsplaner, kandidatregler, kadens

Innehåll: (1) Upptäcktskällor · (2) Myndigheter · (3) Bank och kredit · (4) Pension · (5) Försäkring · (6) Vård · (7) Arbete, fack, a-kassa · (8) Bostad · (9) Fordon · (10) Hushållsavtal och abonnemang · (11) Familj och barn · (12) Juridik · (13) Digitala konton · (14) Kandidatregler · (15) Standardkadens

Adresser anges på domännivå; inloggningssidan heter nästan alltid "Logga in" eller "Mina sidor" och nås från startsidan. Webbplatser byggs om – går en läsplan inte att följa ordagrant, leta efter samma *innehåll* under annat namn och notera avvikelsen i passloggen.

**Läsplan** = vilka sidor som läses, i ordning. **Extrahera** = vad som blir registerrader eller fält. **Avslöjar** = vilka andra relationer källan räknar upp (det är detta som gör en källa till upptäcktskälla).

---

## 1. Upptäcktskällor (första passet)

### Kivra – kivra.com
- **Inloggning**: BankID.
- **Läsplan**: (1) Inkorgen, hela listan, nyast först, scrolla/paginera till slutet – avsändare, titel, datum för *varje* post, även gamla. (2) Öppna och läs: alla poster från de senaste 12 månaderna med ord som faktura, påminnelse, inkasso, besked, beslut, årsbesked, försäkringsbrev, lönespecifikation, kreditupplysning. (3) Fliken för betalningar/fakturor om den finns (obetalda).
- **Extrahera**: en kandidatrad per unik avsändare (myndighet, bolag, inkasso) med äldsta och nyaste datum; obetalda fakturor med belopp och förfall; årsbesked (CSN-skuld, pensionskapital); vem som tagit kreditupplysning och när.
- **Avslöjar**: i princip varje myndighets- och försäkringsrelation, kreditgivare, inkasso, fack, elbolag som skickar digitalt. En avsändare som slutat skicka (t.ex. ett elbolag 2023) är en fråga: bytt leverantör eller oavslutat avtal?
- **Alternativ**: Min myndighetspost (minmyndighetspost.se) om personen valt den i stället. Samma läsplan, bara myndigheter.

### Huvudbanken (internetbanken)
- **Inloggning**: BankID.
- **Läsplan**: (1) Kontoöversikt – alla konton med saldo (inkl. sparkonton, ISK, barnkonton). (2) Lån och krediter – bolån, blancolån, kortkredit, räntor, bindningstid. (3) Kort – alla kort, typ, utgångsdatum, årsavgift. (4) Autogiro/medgivanden – varje mottagare. (5) Stående överföringar och framtida betalningar. (6) E-faktura – anslutna fakturautställare. (7) Transaktioner 13 månader per konto – exportera CSV om möjligt, annars läs månad för månad.
- **Extrahera**: en rad per konto (typ, saldo, delat/eget), per lån, per kort, per autogiro, per stående överföring, per e-fakturaanslutning. Transaktionerna körs genom kandidatregeln "återkommande mottagare".
- **Avslöjar**: nästan alla abonnemang, försäkringspremier, lånebetalningar, fackavgifter, förskoleavgifter – allt som dras regelbundet. Kontoutdraget är den näst bästa upptäcktskällan efter Kivra.
- **Observera**: ett konto med autogiro till en fakturautställare som saknas i Kivra är en kandidat. En mottagare som dras varje månad utan att personen nämnde den i intervjun är alltid en kandidat.

### Skatteverket – skatteverket.se ("Mina sidor")
- **Inloggning**: BankID.
- **Läsplan**: (1) Inkomstdeklarationen (senaste) – inkomster, avdrag, slutlig skatt. (2) **Kontrolluppgifter** (den sida som listar vad arbetsgivare, banker, försäkringsbolag och fondbolag rapporterat) – varje uppgiftslämnare är en relation. (3) Skattekontot – saldo, kommande skatt, återbetalning. (4) Folkbokföring – adress, familj, fastighet om registrerad. (5) Fastighetstaxering om personen äger. (6) Rot/rut om använt.
- **Extrahera**: taxerad inkomst, slutlig skatt, skattekontosaldo; en kandidatrad per uppgiftslämnare som inte redan finns i registret.
- **Avslöjar**: *varje* bank och försäkringsbolag som betalat ränta, utdelning eller har kapital registrerat – inklusive konton personen glömt. Den bästa källan för "finns det en bank till?".

### minPension – minpension.se
- **Inloggning**: BankID.
- **Läsplan**: (1) Översikten – allmän pension (inkomst-, premie-), tjänstepension per bolag, privat pension. (2) Varje tjänstepensionsrad: bolag, avtal, kapital, förvaltningsform (trad/fond), återbetalningsskydd, senast uppdaterad. (3) Prognosen vid 65/67/69 (eller den ålder personen valt) – anteckna vilken lön prognosen bygger på. (4) Varningar ("ofullständiga uppgifter", bolag som inte rapporterar).
- **Extrahera**: en rad per pensionsdel (bolag, avtal, kapital, form, skydd); prognos som nyckeltal; registrerad lön.
- **Avslöjar**: alla pensionsbolag, gamla vilande tjänstepensioner från tidigare arbetsgivare, privata pensionsförsäkringar. Ett bolag som minPension listar men som inte finns i Kivra är en inloggning som inte gjorts på länge.

### Kreditupplysning – UC (minuc.se / Kreditkollen) eller Creditsafe
- **Inloggning**: BankID. Kopior av upplysningar som tagits om personen kommer dessutom till Kivra från både UC och Creditsafe – de är ofta den snabbaste vägen till "vem har frågat".
- **Läsplan**: (1) Skulder och krediter – kreditgivare, beviljad kredit, utnyttjad. (2) Betalningsanmärkningar, skuldsaldo hos Kronofogden. (3) **Förfrågningar** – vem som tagit upplysning de senaste 12 månaderna (= vem personen sökt kredit/avtal hos). (4) Kreditvärdighet/score.
- **Extrahera**: en rad per kredit; anmärkningar och Kronofogdesaldo som nyckeltal; varje förfrågande bolag som kandidat.
- **Avslöjar**: krediter hos nischaktörer (delbetalningar, kreditkort) som inte syns i huvudbanken; mobil-/bredbandsoperatörer (de tar upplysning vid tecknande); hyresvärdar.

---

## 2. Myndigheter

### Försäkringskassan – forsakringskassan.se
- **Läsplan**: Mina sidor → (1) Utbetalningar 12 mån (ersättningstyp, belopp, datum). (2) Pågående ärenden och beslut. (3) SGI (sjukpenninggrundande inkomst) om synlig. (4) Tandvård – högkostnadsskydd och ATB (allmänt tandvårdsbidrag) om synligt.
- **Extrahera**: ersättningsmönster (vilka dagar, hur ofta), pågående ärenden med frist, SGI.
- **Kadens**: månad om pågående ersättning, annars kvartal.

### Pensionsmyndigheten – pensionsmyndigheten.se
- **Läsplan**: Mina sidor → allmän pension, premiepensionsval (fonder/AP7), efterlevandeskydd, Orange kuvert.
- **Extrahera**: premiepensionsfonder, valt skydd. (Kapitalet tas från minPension.)
- **Kadens**: år (Orange kuvert i mars).

### CSN – csn.se
- **Läsplan**: Mina sidor → (1) Lån: skuld, årsbelopp, betalplan, ränta. (2) Pågående bidrag/lån om studerande. (3) Beslut.
- **Extrahera**: total skuld (datum), årsbelopp, förfallodagar, betalsätt (autogiro/avi).
- **Kadens**: år (årsbesked januari); månad om studerande.

### Kronofogden – kronofogden.se
- **Läsplan**: Mina sidor → skuldsaldo (som gäldenär), pågående mål (som gäldenär *eller* sökande/borgenär – skillnaden är avgörande, skriv rätt).
- **Extrahera**: saldo (0 kr är också ett värde, med datum); roll per mål.
- **Kadens**: kvartal; månad om saldo > 0.

### Transportstyrelsen – transportstyrelsen.se
- **Läsplan**: Mina sidor/e-tjänster → (1) Mina fordon: reg.nr, ägande sedan, skatt (belopp, förfallomånad), besiktningsperiod, trafikförsäkring (bolag!). (2) Körkort: behörigheter, giltighet, prövotid. (3) Trängselskatt/infrastrukturavgift: beslut och saldo om aktuellt.
- **Extrahera**: en rad per fordon, körkortets giltighetsdatum, trängselskattemönster.
- **Avslöjar**: trafikförsäkringsbolaget per fordon – korskontrollera mot försäkringsdomänen.
- **Kadens**: år; före besiktningsperiod och skatteförfall.

### Kommunen (förskola, skola, avgifter, bygglov) – kommunens e-tjänstportal
- **Läsplan**: barnomsorg (placering, schema, inkomstuppgift, avgift), eventuella tillstånd/bygglov, avfall/VA om kommunalt.
- **Extrahera**: avgift per månad, inkomstuppgift senast lämnad (fel inkomstuppgift ger efterdebitering – en vanlig lucka).
- **Kadens**: år + vid inkomständring.

### Bolagsverket / verksamt.se – om styrelseuppdrag eller egen firma
- **Läsplan**: uppdrag (vilka bolag, roll), firmans status, årsredovisningsfrist.
- **Extrahera**: en rad per uppdrag med roll och ansvar (suppleant är också ansvar).
- **Kadens**: år.

### Övriga att överväga utifrån intervjun
Arbetsförmedlingen (om arbetssökande), Migrationsverket (om aktuellt), Lantmäteriet "Min fastighet" (om ägande – lagfart, inteckningar, servitut), Jordbruksverket (djurhållning, SAM-ansökan om mark brukas), Länsstyrelsen (djurtillstånd), Polisen (vapenlicens, pass – giltighetsdatum).

---

## 3. Bank och kredit

Varje bank är en egen källa med huvudbankens läsplan. För nischaktörer:

- **Klarna** (app/klarna.com): fakturor, delbetalningar, konto/kort, autogiro, kommande dragningar. Extrahera varje öppen betalplan (belopp kvar, slutdatum, ränta).
- **Delbetalningskrediter** (Zaver, Resurs, Qliro, Svea, Walley…): avtal (löptid, ränta, rabattvillkor), betalplan, betalhistorik, OCR fast/rörligt, betalsätt som faktiskt fungerar. Villkor som "räntefritt så länge betalning sker i tid" är registrets viktigaste fält för en sådan kredit.
- **Robotrådgivare / nischsparande** (Opti, Lysa, Avanza, Nordnet): innehav, avgift, autogiro, uttag under året. Avgift i procent per år är en rad.
- **Swish**: inget eget register, men Swish-utflöden i kontoutdraget till samma mottagare varje månad (t.ex. en hyra eller delad kostnad) är en relation.

**Fält per kredit**: kreditgivare, typ, skuld (datum), ränta, månadsbelopp, förfallodag, betalsätt, slutdatum, särskilda villkor, status.

---

## 4. Pension

- **Tjänstepensionens valcentral**: Pensionsvalet (kommun/region, AKAP-KR/KAP-KL), Collectum (ITP), Fora (SAF-LO), Valcentralen (KTP m.fl.). Läsplan: nuvarande val för nya premier, pågående flyttar, återbetalningsskydd, familjeskydd.
- **Varje pensionsbolag i minPension-listan** (KPA, AMF, Alecta, SPP, Skandia, Folksam, Länsförsäkringar, Handelsbanken Liv…): kapital, fondval/portfölj, avgift (fast + procent), pensionsålder vald, utbetalningstid, förmånstagare, kontaktuppgifter registrerade. Första inloggningen kräver ofta villkorsgodkännande – användaren gör det själv.
- **Folksam GTP / fackliga tjänstepensioner** från tidigare anställningar: ofta små, vilande potter med fast avgift som äter kapitalet. En rad per pott, flaggad om avgift/kapital > 1 %/år.
- **Privat pensionssparande** (gammalt IPS, kapitalförsäkring): bolag, kapital, avgift.

**Kadens**: kvartal för bolag med pågående flytt eller fondval; år annars (efter Orange kuvert i mars).

---

## 5. Försäkring

Försäkringar är den domän där luckor är vanligast och dyrast. Läsplanen per bolag (Folksam, Länsförsäkringar, If, Trygg-Hansa, Moderna, Dina, Hedvig, ICA Försäkring, Agria, Sveland…):

- **Läsplan**: Mina sidor → (1) Alla försäkringar: typ, objekt (adress/reg.nr/djur/person), omfattning (grund/plus), självrisk, premie, betalperiod, förnyelsedatum. (2) Förmånstagare på liv/olycksfall. (3) Pågående skadeärenden. (4) Betalsätt (autogiro/faktura/via fack).
- **Extrahera**: en rad per försäkring. Fält: bolag, typ, objekt, omfattning, självrisk, premie/mån, förnyelse, betalsätt, ägare (egen/partner/delad).
- **Via facket**: förbund bär ofta inkomstförsäkring, gruppliv (TGL via arbetsgivare är en annan sak), olycksfall, sjukförsäkring, hem- och barnförsäkring med rabatt – läs förbundets Mina sidor (avsnitt 7). Ingen vet att de har dem.
- **Via arbetsgivaren**: tjänstegrupplivförsäkring (TGL), avtalsgruppsjukförsäkring (AGS), trygghetsförsäkring vid arbetsskada (TFA) – kollektivavtalade, ingen inloggning, men de ska stå i registret så att "liv" och "olycksfall" inte dubbeltecknas.
- **Via betalkort/bank**: reseskydd, avbeställningsskydd, ID-skydd – bankens kortsida.

**Luckkontroll** (Fas 6): hem · olycksfall vuxen · liv (om barn/bolån) · barnförsäkring (om barn) · inkomstförsäkring (om fack) · fordon (hel/halv) · djur · fritidshus · reseskydd. Varje tom cell är en lucka, inte nödvändigtvis ett fel – rådgivningen avgör.

**Kadens**: vid förnyelse (registrera `nästa koll` = förnyelse − 30 dagar); annars år.

---

## 6. Vård

- **1177** – 1177.se: Mina sidor → (1) Bokade tider och remisser. (2) Journalen (läs *inte* journaltexten för registret – bara vilka vårdgivare som finns och senaste besök). (3) Recept (Läkemedelskollen via E-hälsomyndigheten, lakemedelskollen.ehalsomyndigheten.se) – aktiva recept, uttag kvar, högkostnadsskydd läkemedel (nivå, periodslut). (4) Högkostnadsskydd sjukvård – var i trappan, periodslut. (5) Fakturor/avgifter om regionen visar dem.
- **Privata vårdgivare** (psykiatri, fysio, tandvård, optiker med betalplan): deras egna portaler eller fakturor i mejl/Kivra. En rad per vårdgivare: avtal/abonnemang, faktureringskanal, betalhistorik, inkassorisk (de små fakturorna är de som går till inkasso).
- **Tandvård**: tandläkarens portal eller faktura; Försäkringskassans tandvårdsstöd (ATB-saldo, högkostnadsskydd tandvård) via forsakringskassan.se.
- **Hälsouppgifter i registret**: bara relationer, kanaler, belopp och datum. Diagnoser, journaltext och läkemedelsnamn hör inte hemma i registret – de finns hos källan. Undantag: om användaren uttryckligen vill ha en medicinlista för egen överblick, lägg den i en separat fil `Vård/medicinlista.md` som inte citeras i chatten.
- **Kadens**: kvartal om högkostnadsperiod pågår eller privata fakturor finns; annars år.

---

## 7. Arbete, fack, a-kassa

- **Lönespecifikation** (arbetsgivarens portal, Kivra eller mejl): grundlön, tjänstgöringsgrad, avdrag (föräldraledighet, VAB, karens), semesterdagar kvar, skattetabell, ackumulerat brutto/skatt. En rad "anställning" + nyckeltal per månad i snapshoten.
- **Kollektivavtal**: avgör tjänstepension (avsnitt 4), avtalsförsäkringar (avsnitt 5), friskvårdsbidrag, semestervillkor. Hämta avtalsnamn från lönespec/arbetsgivare.
- **Fackförbund** (SSR, Vision, Kommunal, Unionen, Sveriges Ingenjörer, Lärarförbundet…): Mina sidor → medlemskap, avgift, inkomstförsäkring (nivå, kvalifikationstid, tak), gruppförsäkringar, betalsätt (löneavdrag/autogiro).
- **A-kassa**: medlemskap sedan, avgift, betalsätt. Avgiften dras ibland från ett annat konto än fackavgiften – en vanlig "okänd dragning".
- **Friskvårdsbidrag**: belopp, period, hur mycket som nyttjats (en lucka om 0 kr nyttjat i november).
- **Kadens**: år; månad för lönespec om triage finns (lönespec via Kivra läses av triagen).

---

## 8. Bostad

- **Hyresrätt**: hyresvärd, hyra, förfallodag, betalsätt, uppsägningstid, kontraktets datum. Källa: kontrakt (Drive/papper), hyresavi, kontoutdrag.
- **Bostadsrätt**: förening, avgift, lån (bank), pantsättning, andelstal; föreningens portal om den finns.
- **Villa/gård**: lagfart och inteckningar (Lantmäteriet Min fastighet), bolån per bank (ränta, bindningstid, amortering, nästa villkorsändring), fastighetsavgift (Skatteverket), VA/avfall/sotning (kommun), el (avsnitt 10), eventuell arrende/mark (Jordbruksverket).
- **Kadens**: vid villkorsändring för bolån (`nästa koll` = ändringsdatum − 60 dagar); år annars.

---

## 9. Fordon

Per fordon: reg.nr, ägare, inköpsdatum, lån/leasing (bank, kvar, slutdatum), försäkring (bolag, nivå, premie, förnyelse), skatt (belopp, förfallomånad – Transportstyrelsen), besiktning (period), trängselskatt (autogiro eller avi), verkstad/service senast. Källor: Transportstyrelsen, försäkringsbolaget, banken, kontoutdrag.

**Kadens**: år + `nästa koll` före skatt, besiktning och förnyelse.

---

## 10. Hushållsavtal och abonnemang

Hittas nästan uteslutande i kontoutdraget (kandidatregel "återkommande mottagare"). Per avtal: leverantör, vad, belopp/mån, bindningstid, uppsägningstid, betalsätt, vem som betalar (egen/delad/partner).

- **El**: alltid två relationer – elnät (bunden till adressen, byts inte) och elhandel (avtal, fast/rörligt, slutdatum). Saknas elhandel i utdraget och Kivra: lucka ("anvisat avtal", ofta dyrt).
- **Bredband, mobil, TV**: operatör, bindning, hårdvarudelbetalning.
- **Hemlarm, sophämtning, vatten, sotning**: ofta kommunala eller årsvisa – syns bara i årsutdraget.
- **Gym, streaming, prenumerationer, molnlagring, appköp, AI-tjänster, spelabonnemang**: belopp, förnyelsedag, uppsägningstid (gym har ofta 1–3 månader).
- **Välgörenhet, medlemskap, lotterier**: månadsgivande, föreningar.

**Rådgivningens klassiska fynd**: dubbla tjänster (två molnlagringar), gym som inte används, kort som drar årsavgift för ett skydd som också finns i hemförsäkringen.

**Kadens**: månad via kontoutdrag (Pengakoll); aktiv genomgång kvartal.

---

## 11. Familj och barn

- **Förskola/skola**: kommunens portal eller fristående förskolas system (schema, avgift, köplats, vårdnadshavare registrerade, inkomstuppgift).
- **Barnbidrag/flerbarnstillägg** (Försäkringskassan): mottagare (vem av föräldrarna), belopp.
- **Underhåll** om aktuellt (Försäkringskassan eller avtal).
- **Barnförsäkring** (avsnitt 5), **barnsparande** (bank – vems namn kontot står i avgör beskattning och förfoganderätt).
- **Vårdnad/föräldraskap** (Skatteverket – bevis finns i Kivra).
- **Kadens**: år; månad för avgifter via kontoutdrag.

---

## 12. Juridik

Inget register att logga in i; källan är dokument (Drive, bankfack, jurist) och intervjun. Rader: testamente (finns/saknas, var, datum), framtidsfullmakt, samboavtal/äktenskapsförord, förmånstagarförordnanden (per försäkring/pension – de är registrets juridiskt tyngsta fält), fullmakter (bank, anhörigbehörighet), begravningsförsäkring/-önskemål.

Saknas allt: en lucka med hög prioritet om personen har barn, sambo utan avtal eller gemensamt lån.

**Kadens**: år.

---

## 13. Digitala konton

Per plattform: konto (e-post), betalmetod kopplad (kort ••nnnn), prenumerationer och förnyelsedatum, 2FA på/av, återställningsmetod. Källor: Google-kontots prenumerationssida (pay.google.com / myaccount), Apple-ID, PlayStation/Xbox/Steam/Nintendo, Amazon, Spotify, Netflix, AI-tjänster.

**Lösenordshanterare**: finns/saknas är en rad; innehållet läses aldrig.

**Domäner, webbhotell, e-postkonton**: förnyelsedatum (en bortglömd domän är en förlorad identitet).

**Kadens**: kvartal (kort byts, prenumerationer förnyas).

---

## 14. Kandidatregler

Reglerna körs på varje källa efter passet och producerar rader med status `kandidat` + fältet `bekräfta via`. En kandidat blir `verifierad` först när den föreslagna källan lästs eller användaren bekräftat med chip (då `obekräftad` tills källan lästs).

| Om detta syns… | …blir det en kandidat | bekräfta via |
|---|---|---|
| Avsändare i Kivra utan rad i registret | relation med den avsändaren (domän efter avsändartyp) | avsändarens Mina sidor |
| Avsändare i Kivra som tystnat > 18 mån (el, försäkring, fack) | "avslutat eller flyttat?" | kontoutdrag (dras något?) → Mina sidor |
| Återkommande mottagare i kontoutdrag (≥ 3 ggr på 13 mån, liknande belopp) | abonnemang/försäkring/lån hos mottagaren | mottagarens Mina sidor eller mejlbekräftelse |
| Engångsbelopp > 2 000 kr till okänd mottagare | fråga till användaren (chip) | användaren |
| Autogiromedgivande utan matchande dragning 3 mån | "vilande medgivande – avsluta?" | användaren |
| E-fakturaanslutning till okänd utställare | relation | utställarens Mina sidor |
| Uppgiftslämnare i Skatteverkets kontrolluppgifter utan rad | konto/försäkring hos uppgiftslämnaren | uppgiftslämnarens Mina sidor |
| Pensionsbolag i minPension utan rad | tjänstepension hos bolaget | bolagets Mina sidor |
| Kreditförfrågan i UC/Creditsafe senaste 12 mån utan rad | avtal/kredit hos förfrågaren | förfrågarens Mina sidor eller mejl |
| Trafikförsäkringsbolag hos Transportstyrelsen utan rad | fordonsförsäkring | bolagets Mina sidor |
| Fackförbund i lönespec (avdrag) utan rad | medlemskap + fackliga försäkringar | förbundets Mina sidor |
| Kollektivavtal i lönespec | avtalsförsäkringar TGL/AGS/TFA + valcentral | valcentralen |
| Mejl "välkommen"/"din prenumeration"/"ditt avtal" senaste 24 mån | abonnemang | avsändarens konto |
| Mejl "uppsägning bekräftad" | sätt status `avslutad` på matchande rad | – |
| Vårdgivare i 1177 med privat faktura | vårdrelation med fakturakanal | vårdgivarens portal/mejl |
| Partnerns namn på delad sida | rad med `ägare: partner` – bara om samtycke | – |

Regeln för alla: hellre en kandidat för mycket som användaren avfärdar med en chip, än en relation som aldrig hittas.

---

## 15. Standardkadens (förslag till Fas 7)

| Domän | Kadens | Trigger utöver kadens |
|---|---|---|
| Bank (konton, kort, autogiro) | månad (via CSV/Pengakoll) · aktiv inloggning kvartal | räntebesked, nytt kort |
| Kredit/delbetalning | månad tills avslutad | varje förfallodag (triage) |
| Kivra | månad | – (triage läser aviseringar) |
| Skatteverket | mars–april (deklaration) + skattekonto kvartal | beslut om slutlig skatt |
| Försäkringskassan | månad om pågående ersättning, annars kvartal | beslut |
| CSN | januari (årsbesked) | – |
| Kronofogden | kvartal | – |
| Pension (minPension + bolag) | kvartal | pågående flytt → månad; Orange kuvert mars |
| Försäkring | förnyelse − 30 dagar | skada |
| Vård | kvartal | ny privat faktura |
| Arbete/fack | år | ny lönespec (triage) |
| Bostad/bolån | villkorsändring − 60 dagar; år | räntebesked |
| Fordon | skatt/besiktning/förnyelse − 30 dagar | – |
| Hushållsavtal | kvartal (aktiv) · månad (utdrag) | bindningstid − 30 dagar |
| Familj/barn | år + vid inkomständring | – |
| Juridik | år | livshändelse |
| Digitalt | kvartal | kortbyte |

---

## 16. Tillägg i version 4: företag, utland, barn i flera hushåll, skulder

Använd de här delarna när intervjun eller en källa visar att de är aktuella. Samma regler som annars: en rad per relation, källa och datum, läs men rör aldrig.

### Eget företag (enskild firma, handelsbolag, aktiebolag)

Fråga: hur många företag, vilken form, vem som sköter bokföringen, och när moms senast redovisades. En rad per företag och per relation företaget har, märkt `ägare: företag <namn>`. Håll isär privat och företag i registret och i alla listor.

- **Skatteverket, företagets sidor**: skattekontots saldo och förfallna belopp, moms (period, nästa redovisning), arbetsgivardeklaration, F-skatt och preliminärskatt, förseningsavgifter, förelägganden.
- **Bolagsverket / verksamt.se**: status, styrelse och firmatecknare, frist för årsredovisning, förelägganden.
- **Företagskontot i banken**: saldo, autogiron, kort, krediter. Utdrag som CSV som för privatkontot.
- **Bokföringsprogram** (Fortnox, Visma, Bokio eller liknande): obetalda kundfakturor, obetalda leverantörsfakturor, senast bokförda datum.
- **Redovisningsbyrå eller bokförare**: en rad med kontakt och vad de sköter och inte sköter. Det sista är ofta en lucka.
- **Övrigt**: företagsförsäkring, tjänstepension i eget bolag, leasing, lokal, anställda.
- **Kadens**: månad för skattekonto och fakturor, annars kvartal. Frister för moms, arbetsgivardeklaration och årsredovisning blir åtgärder med datum.

### Företag, konton eller tillgångar i ett annat land

Fråga vilket land och vad som finns där (företag, bankkonto, bostad, investeringar, skatteplikt). Rader märks `land: <land>`.

- Svenskt BankID fungerar inte. Personen loggar in på det sätt som gäller där; skillen läser på samma villkor som annars.
- Källor att leta efter: banken, skattemyndigheten, bolagsregistret, och den som sköter bokföringen där. Finns ingen läsplan för en källa: läs översiktssidan, obetalt och frister, och skriv en rad i friktionsloggen om vad sidan hette och visade.
- Anta ingenting om det andra landets regler ur minnet. Slå upp myndighetens egen sida, ange källan, och skriv det som "enligt <myndighet>, läst <datum>".
- Frågor om skatt mellan två länder (var något ska beskattas, dubbelbeskattning, var bolaget hör hemma) besvaras inte. De blir en rad i Luckor med förslaget att ta dem med en rådgivare som kan båda länderna, och skillen hjälper till att ställa samman underlaget.
- Sidor på ett annat språk läses som de är; sammanfatta på svenska och behåll originalets namn på poster och belopp i originalvalutan.

### Brasilien

Startpunkt för den som har företag, konton eller skulder i Brasilien. Bekräftat mot gov.br 2026-12-21 är Banco Centrals rapporter och tjänsten för skulder hos Receita Federal; övriga namn bekräftas mot myndighetens egen sida vid första passet. Inloggningen är personens **conta gov.br** (med CPF), och flera tjänster kräver nivå prata eller ouro. Personen loggar in själv. Fungerar inte inloggningen från utlandet: skriv det i Luckor och friktionsloggen, lös det inte åt personen.

De brasilianska källorna räknar upp relationer på samma sätt som Kivra och kreditupplysningen gör i Sverige:

- **Banco Central, Meu BC / Registrato** (gov.br): rapporten *Contas e Relacionamentos em Bancos (CCS)* listar alla banker och institut där personen har eller har haft konto. *Empréstimos e Financiamentos (SCR)* listar lån och krediter. *Câmbio e Transferências Internacionais* visar överföringar till och från utlandet och är en ledtråd till konton i andra länder. Dessutom *Chaves Pix* och *Cheques sem Fundos (CCF)*. *Valores a Receber (SVR)* visar pengar som ligger kvar hos banker. Varje institut i rapporterna blir en kandidatrad.
- **Receita Federal, Minhas dívidas e pendências**: skulder och öppna ärenden hos Receita Federal och PGFN, med Relatório de Situação Fiscal. Gäller både CPF och CNPJ; för ett företag krävs att personen står som delägare eller företrädare i bolagets QSA.
- **Företaget (CNPJ)**: registreringsuppgifter och status, delägare och företrädare (QSA), bolagsform och skatteupplägg. Fråga vem som är *contador* (den som sköter bokföringen) och skriv en rad med vad den personen sköter. Skatter och avgifter till delstat och kommun kan finnas utöver de federala; fråga contadorn i stället för att gissa.
- **Kreditupplysning**: Serasa och SPC visar betalningsanmärkningar (*negativação*) och vilka som har registrerat dem.
- **Bankerna själva**: en rad per konto som CCS-rapporten visar, lästa i bankens egen internetbank när personen loggat in.

Belopp skrivs i BRL med datum. Portugisiska namn på poster behålls och förklaras på svenska i en bisats. I lätt läge läses Receita Federals skulder och SCR-rapporten i det första, brådskande passet om personen har företag eller lån där.

### Konton och bolag i fler länder

Någon med affärer i ett land har ofta konton i fler. Fråga en gång, utan värdering: "Finns det konton, bolag eller tillgångar i något mer land?" med fritext. Inget offentligt register räknar upp en persons konton i andra länder, så källorna är:

- det personen själv säger (rader med status `obekräftad`, märkta `land: <land>`),
- överföringar som syns i kontoutdrag och i Banco Centrals rapport över internationella överföringar,
- post, mejl och papper från banker och ombud,
- den svenska deklarationens kontrolluppgifter, där utländska banker kan förekomma; kontrollera om de finns där.

En rad per konto eller bolag med land, institut, vad det är till för, ungefärligt värde med datum om personen vet, vem som har tillgång, och hur man loggar in. Går det inte att logga in eller minns personen inte: det är en lucka med frågan "hur tar vi reda på det?", inte ett misslyckande. Frågor om vad som ska deklareras eller rapporteras var besvaras inte; de samlas i en lista att ta med till en rådgivare som kan länderna.

### Barn i flera hushåll

En rad per barn och relation. Den andra förälderns egna konton, avtal och ekonomi läses aldrig och efterfrågas inte; registret innehåller bara användarens egna åtaganden och det som står i användarens egna källor.

- **Underhåll**: betalas eller tas emot, belopp, till vem, via Försäkringskassan eller direkt, grund (avtal, dom, överenskommelse), eventuell skuld till Försäkringskassan.
- **Boende och folkbokföring**, **barnbidrag** (vem som är mottagare), **barnförsäkring** (vem som har tecknat, om barnet är försäkrat alls), **barnsparande**, **förskola och skola** (avgift, vem som är betalare).
- Kalla föräldrarna det användaren själv kallar dem. Inga värderingar och inga råd om vårdnad, boende eller umgänge. Sådana frågor hänvisas till kommunens familjerätt eller en jurist.

### Skulder

När Kronofogden, kreditupplysningen, Kivra eller intervjun visar skulder läses de i den här ordningen, eftersom följderna är störst överst: Kronofogden (skuldsaldo, mål, utmätning) → inkasso → skatteskulder och skulder till myndigheter → förfallna fakturor → krediter med hög ränta → övriga lån.

- Per skuld: borgenär, ursprunglig borgenär om den sålts, belopp med datum, ränta och avgifter, nästa datum och vad som händer då, om det finns en avbetalningsplan.
- Skillen kontaktar ingen borgenär, föreslår inga nya lån för att lösa gamla, och bedömer inte om en skuld är riktig. Ser något fel ut: skriv det som en fråga med vart man vänder sig.
- Erbjud alltid att ställa samman en skuldlista ur registret att ta med till kommunens budget- och skuldrådgivning, som är gratis. I lätt läge är det en av de första sakerna som föreslås när skulderna är flera.

### Investeringar utanför de svenska källorna

Utländska depåer, krypto, onoterade bolag och lån till andra syns inte i Skatteverkets kontrolluppgifter. Fråga en gång om det finns sådant. Rader från intervjun är `obekräftad` tills en källa visar dem.

### Apple: iCloud-mejl, Mac och iPhone

För den som har sin mejl på en iCloud-adress (@me.com, @icloud.com, @mac.com) och lever i Apples appar. Räkna inte med kopplingar till iCloud Mail, Apples kalender eller Anteckningar: se efter en gång vad som finns kopplat, och arbeta annars genom webbläsaren.

- **Mejlen**: läs den på icloud.com/mail i webbläsaren. Användaren loggar själv in med sitt Apple-konto och sin kod. Sök efter faktura, påminnelse, inkasso, förfaller, kvitto och prenumeration, och spara en lista på avsändare som för andra källor. Ingen städning, inga raderingar.
- **Mejl till hjälparen**: utan Gmail-koppling skrivs mejlet på icloud.com/mail fram till Skicka. Användaren trycker Skicka själv.
- **Registret** behöver ändå ett Google-konto, eftersom arket och dokumenten bor i Google Drive. Kontot används bara som förvaring och kan skapas med den adress personen redan har. Finns inget: hjälp till att skapa ett vid uppstarten; lösenordet väljer och skriver personen själv.
- **Kalendern**: frister läggs i Google Kalender. För att de ska synas och plinga i Apples kalender på telefonen läggs Google-kontot till bland telefonens kalenderkonton. Slå upp hur det görs i dag på support.apple.com och led personen genom det. Kontrollera med en provhändelse att den syns i telefonen.
- **Webbläsaren**: Safari går inte att läsa i. På datorn, Mac eller pc, används den inbyggda webbläsaren i Claude-appen, eller Chrome med tillägget. Fråga vilken dator personen har innan något installeras. Lösenord som ligger i Apples nyckelring finns inte där: personen skriver dem själv. Skillen hanterar aldrig lösenord.
- **Bara iPhone eller iPad**: intervjun, frågor och lägesbilden fungerar, men inloggningspassen kräver en dator. Säg det tidigt.
- **Apple som källa**: prenumerationer och köp som dras via Apple-kontot (Prenumerationer under Apple-kontot, köphistoriken på reportaproblem.apple.com, kvittomejl från Apple), lagringsplanen i iCloud, och vilka kort som ligger i Plånboken som ledtråd till banker och kortutgivare.
- **Papper och foton**: avtal och fotade brev ligger ofta i iCloud Drive, Filer eller Anteckningar. Fråga, och låt personen dra in filerna i chatten.

### Mejl som inte är Gmail

Fråga vilka mejladresser personen har. Finns ingen koppling för en adress läses den som en källa i ett webbpass: sök i inkorgen efter faktura, påminnelse, inkasso, förfaller, och spara en lista på avsändare. Ingen städning av inkorgen, inga raderingar, inga svar.
