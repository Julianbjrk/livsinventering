# Datamodell – var allt bor och hur det ser ut

Principen: **ett register, många källor, en översikt.** Registret (ett ark) är den enda platsen som räknas som sanning om *vilka relationer som finns*. Källorna (snapshots och exporter) är bevisen. Översikten (ett dokument) är berättelsen. Blanda inte: en siffra i översikten utan rad i registret är en gissning.

## Drive-struktur

Skapa (eller återanvänd) en mapp. Finns redan en mapp för privatekonomi med ett statusblad och en budgettabell: lägg `Livsinventering` som undermapp där och länka till det som finns i stället för att kopiera.

```
Livsinventering/
├── Register (Google Sheet)         ← flikar: Register · Luckor · Åtgärder · Logg · Kadens
├── Översikt (Google Doc)           ← assets/oversikt-mall.md, uppdateras på plats
├── Källor/
│   ├── Kivra/2026-11-03.md         ← snapshot per källa och datum (se format nedan)
│   ├── Nordea/2026-11-03.md
│   ├── Nordea/2026-11-03_Personkonto.csv   ← rå export, aldrig citerad i chatten
│   ├── Skatteverket/2026-11-03.md
│   └── …
├── Dokument/                       ← avtal, försäkringsbrev, kontrakt som användaren lägger dit
└── Vård/                           ← bara om användaren vill (medicinlista m.m.), citeras aldrig
```

Finns redan en Drive-mapp "Kontoutdrag" som en Pengakoll-rutin läser: fortsätt lägga bankexporter där (samma namnkonvention) och länka från Källor/ i stället för att dubbellagra.

Projektdokument i Claude (`Projects project_write`): en kort `claude/livsinventering-status.md` med länkar till mappen, registret och översikten, senaste körning, nästa planerade pass. Det är den fil en ny chatt läser först.

## Fliken Register

Kolumnhuvuden (exakt dessa, se `assets/register-kolumner.csv`):

| kolumn | innehåll | exempel |
|---|---|---|
| id | löpnummer R-nnn, ändras aldrig | R-017 |
| domän | en av: Myndighet · Bank · Kredit · Sparande · Pension · Försäkring · Vård · Arbete · Fack · Bostad · Fordon · Hushållsavtal · Abonnemang · Familj · Juridik · Digitalt | Försäkring |
| aktör | bolaget/myndigheten | Agria |
| typ | vad relationen är | Djurförsäkring hund |
| objekt | vad den gäller | Bella (hund) |
| identifierare | **maskerad**: fyra sista tecken | ••4817 |
| belopp | kr per period, med period | 948 kr/mån |
| värde | saldo/kapital/skuld om relevant, med datum i källa-kolumnen | 186 368 kr |
| periodicitet | mån · kvartal · år · engång · löpande | år |
| förfall/förnyelse | nästa datum som spelar roll | 2027-05-01 |
| kanal | var aviseringar kommer: Kivra · mejl <adress> · app · post · autogiro | autogiro ICA-konto |
| inloggning | BankID · lösenord · app · ingen | BankID |
| ägare | egen · partner · delad · barn <namn> | egen |
| status | se statusordlistan | verifierad |
| källa | aktör + datum för senaste bekräftelse | Agria 2026-11-03 |
| kontrollerad | ISO-datum för senaste läsning | 2026-11-03 |
| nästa koll | ISO-datum | 2027-04-01 |
| anteckning | fritext, kort, inga personuppgifter | Självriskbonus; jämför Sveland/Dina före förnyelse |
| bekräfta via | bara för kandidater: föreslagen källa | Agria Mina sidor |

Regler:
- **En rad per relation**, inte per dokument eller transaktion. Ett konto är en rad; ett lån är en rad; en försäkring är en rad; ett autogiro till en aktör som redan har en rad är inte en ny rad utan ett fält (`kanal`).
- **Rader raderas aldrig.** Avslutade relationer får status `avslutad` och behåller sin historik i anteckningen. Ett register som minns vad som fanns är det som fångar "elbolaget som slutade skicka 2023".
- **Identifierare maskeras alltid.** Kontonummer, kortnummer, försäkringsnummer, OCR, personnummer: fyra sista tecken med `••` framför. Fullständiga nummer finns hos källan och, om användaren vill, i Dokument/ – aldrig i registret, översikten, chatten eller Claudes minne.
- **Belopp bär sin period** ("948 kr/mån", inte "948").
- **Datum i ISO** (YYYY-MM-DD) i kolumnerna; i chatten dd/mm.

## Statusordlista

| status | betyder | sätts av |
|---|---|---|
| kandidat | dök upp i en källa, inte bekräftad av användaren eller egen källa | kandidatregel |
| obekräftad | användaren säger att den finns, ingen källa läst | intervju / chip |
| verifierad | läst hos källan, datum i `källa` | webbpass / dokument |
| inaktuell | `nästa koll` passerad med > 2 kadensperioder | uppdateringskörning |
| oklar | källor motsäger varandra eller något saknas; `anteckning` säger vad | webbpass |
| avslutad | relationen finns inte längre; datum i `anteckning` | webbpass / chip |
| ej tillåten | partnerns/annans relation utan samtycke – raden finns bara som platshållare utan uppgifter | Runda 5 |

Statusen är det som gör rådgivningen ärlig: "du har hemförsäkring (obekräftad)" och "du har hemförsäkring (verifierad If 2026-11-03)" är två olika påståenden.

## Fliken Luckor

| kolumn | innehåll |
|---|---|
| id | L-nnn |
| domän | som i Register |
| lucka | vad som borde finnas men inte hittats, en mening |
| varför det spelar roll | en mening, konkret (vad kostar det / vad händer) |
| bekräfta via | källa eller fråga till användaren |
| prioritet | hög · medel · låg |
| status | öppen · bekräftad lucka · stängd (hittades) · accepterad (användaren väljer att inte ha) |
| uppdaterad | ISO |

Luckor skapas av luckkontrollerna i `domankatalog.md` (försäkring, el, juridik) och av kandidatregler som inte gick att bekräfta.

## Fliken Åtgärder

| kolumn | innehåll |
|---|---|
| id | A-nnn |
| åtgärd | imperativ, en rad |
| varför | konkret konsekvens |
| frist | ISO eller "ingen" |
| hör till | R-nnn / L-nnn |
| todoist_id | om uppgiften skapats i Todoist (bara med chip-godkännande) |
| status | föreslagen · godkänd · klar · avfärdad |
| uppdaterad | ISO |

Skillen *föreslår* åtgärder; användaren *godkänner* dem med chips. En åtgärd som godkänns skapas i Todoist (projekt användaren valt) med beskrivning = varför + länk till registerraden, och `todoist_id` skrivs tillbaka.

## Fliken Logg

| datum | körning | källa | lästes | hittades | problem |
|---|---|---|---|---|---|
| 2026-11-03 | full, pass 1 | Kivra | 304 poster, 12 mån öppnade | 31 avsändare, 2 obetalda | årtal saknas i listan |

En rad per källa per körning. Loggen är hur en uppdateringskörning vet vad som redan är gjort.

## Fliken Friktionslogg

| datum | fas | vad hände | varför | vad gjordes i stället | kategori (steg hoppat · källa oläsbar · fritext-chip · överflödig fråga · saknad fråga · preferens · regel fel · verktyg/koppling) |
|---|---|---|---|---|---|

Inga belopp, namn, identifierare eller hälsa – loggen är råmaterialet till implementationsrapporten (SKILL.md Fas 8) och ska kunna lämna hushållet.

## Fliken Kadens

| domän | kadens | nästa körning | senaste körning | anteckning |
|---|---|---|---|---|

Fylls i Fas 7 från standardkadensen efter användarens justeringar. Uppdateringskörningen läser denna flik först.

## Snapshot-format (Källor/<aktör>/<datum>.md)

```markdown
# <Aktör> – <YYYY-MM-DD>
Lästes av: <körning> · Inloggning: <BankID/…> · Sidor lästa: <lista>

## Sammanfattning
3–6 rader: vad källan visar just nu, med belopp och datum.

## Registerrader som bekräftades
R-017 Agria hund – premie 948 kr/mån, förnyelse 2027-05-01, självriskbonus ja

## Nya kandidater
- <aktör> – sågs som <var>, <datum> → bekräfta via <källa>

## Oklart
- <vad som inte gick att avgöra och varför>

## Inte läst
- <sidor som hoppades över och varför>
```

Snapshoten är kort. Råtexten ligger bredvid som `.txt`/`.csv` om den behövs igen; den är inte en del av det som läses i nästa körning.

## Delat hushåll – två register och ett gemensamt

När två personer i samma hushåll båda använder skillen uppstår frågan var det delade ska bo: hyran, det gemensamma kontot, barnens försäkringar, elavtalet. Lösningen är tre register, inte ett:

- **Var sitt personligt register** (egna konton, egen pension, egna abonnemang, egen vård) – privat, i var sin Drive.
- **Ett hushållsregister** (`Livsinventering – Hushåll`, delad Drive-mapp som båda äger) med samma kolumner, där varje rad har `ägare: delad` eller `ägare: <namn>` för sådant som är den enes men rör båda (partnerns bilförsäkring när bilen är gemensam). Det gemensamma kontot, hyran, barnens rader och hushållsavtalen bor här.
- Varje personligt register har en rad per relation som ligger i hushållsregistret, med typ `→ hushåll` och länk, så att den personliga översikten blir komplett utan att dubbellagra.

Samtycke: den första som kör skillen svarar i Runda 5 om partnern vet om det; hushållsregistret skapas först när båda har kört (eller när den ena uttryckligen säger att partnern är med på det). Tills dess markeras delade rader `delad – ej läst` i det personliga registret.

Pengaläget för triagen kan vara gemensamt (ett statusblad båda kör sina kedjor mot) eller personligt – välj gemensamt när ekonomin är gemensam, annars personligt med en `konto`-kolumn som skiljer eget från gemensamt.

## Maskning och vad som aldrig lagras

- Maskera innan något skrivs till register, snapshot, översikt eller chatt: personnummer (hela), konto-/kort-/försäkringsnummer (fyra sista), OCR (hela – finns på fakturan), adresser till andra än användaren, namn på tredje part i myndighetsärenden (t.ex. gäldenärer där användaren är borgenär).
- Journaltext, diagnoser, läkemedel: inte i registret. Bara i `Vård/` om användaren uttryckligen vill, aldrig i chatten.
- Lösenord, engångskoder, BankID-uppgifter: skrivs aldrig någonstans, läses aldrig från en sida.
- Partnerns och barns uppgifter: bara med samtycke (Runda 5), alltid med `ägare` satt.
- Claudes minne (projektminnet) får: länkar till mappen/registret/översikten, kadenser, beslut användaren tagit, var saker ligger. Inte belopp, inte skulder, inte hälsa, inte identifierare.
