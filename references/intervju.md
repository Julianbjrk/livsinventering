# Intervjun (Fas 1)

Intervjun är kort av ett skäl: minnet är en dålig källa. Den som intervjuas minns två av fem försäkringar och inget av de autogiron som drar 89 kr i månaden. Det intervjun *kan* ge är (a) vilka upptäcktskällor som finns – vilka banker, vilket pensionsavtal, vilken kommun – och (b) vad personen själv oroar sig för, eftersom det styr vad rådgivningen ska prioritera.

Allt som sägs får status **obekräftad**. Det är inte misstro; det är det som gör registret trovärdigt senare.

## Format

- Alltid `AskUserQuestion`. Max 4 frågor per anrop. `header` ≤ 12 tecken.
- `multiSelect: true` när svaret är en lista (banker, försäkringsbolag, abonnemang). Användaren kan alltid skriva fritt via "Other", så lägg de 3–4 vanligaste som alternativ och lita på fritexten för resten.
- Varje `question` är självförklarande: vad det gäller och varför det frågas. Personen ser kanske bara dialogen.
- Hoppa över det som redan är känt från Fas 0 (projektminne, tidigare register, tidigare körningar). Att fråga om det som redan finns filat är det snabbaste sättet att få personen att tappa förtroendet för processen.
- Mellan rundorna: en mening i prosa om vad rundan gav, inget mer. Ingen sammanfattande lista förrän efter sista rundan.

## Runda 1 – Livssituation

Avgör vilka domäner som alls är aktuella.

| header | fråga | alternativ |
|---|---|---|
| Boende | Hur bor du? Styr om bostadslån, fastighetsavgift, BRF-avgift eller hyresavtal ska letas. | Hyresrätt · Bostadsrätt · Villa/gård (äger) · Annat/delat |
| Hushåll | Vem delar du ekonomi med? Avgör vilka konton som är delade och vems samtycke som behövs innan vi läser dem. | Ensam · Partner (delad ekonomi) · Partner (separat ekonomi) · Partner + barn |
| Arbete | Hur försörjer du dig? Styr lönespec, kollektivavtal, tjänstepension, fack och a-kassa. | Anställd offentlig sektor · Anställd privat · Egen företagare · Studerande/annat |
| Tillgångar | Vad äger du som har egna register? (flerval) | Bil/MC · Husdjur · Fritidshus/mark · Företag/styrelseuppdrag |

## Runda 2 – Pengar och kredit

| header | fråga | alternativ |
|---|---|---|
| Banker | Vilka banker har du konton i? (flerval) Varje bank är ett eget inloggningspass; glömda banker dyker upp i deklarationen senare. | Nordea · Swedbank · SEB · Handelsbanken (+ fritext: Länsförsäkringar, ICA Banken, Avanza, Nordnet, Danske, Skandia…) |
| Krediter | Har du krediter eller delbetalningar utöver bolån? (flerval) Dessa syns ofta bara i kreditupplysningen. | Klarna · CSN · Delbetalning (Zaver, Resurs, Qliro, Svea…) · Kreditkort hos annan bank |
| Sparande | Var sparar du? (flerval) | ISK/fonder (bank) · Robotrådgivare (Opti, Lysa, Nordnet) · Sparkonto hos nischbank · Inget aktivt sparande |
| Inkomstkällor | Får du pengar från andra håll än lön? (flerval) Styr vilka myndigheter som ska läsas. | Försäkringskassan (föräldrapenning, VAB, sjukpenning) · Pensionsmyndigheten · CSN (bidrag) · Annat (hyresintäkt, uppdrag) |

## Runda 3 – Trygghet: försäkring, pension, fack

| header | fråga | alternativ |
|---|---|---|
| Försäkringar | Vilka försäkringsbolag har du något hos? (flerval) Hem, bil, djur, liv, olycksfall, barn – vi reder ut vad som är vad i passet. | Folksam · Länsförsäkringar · If · Trygg-Hansa (+ fritext: Agria, Sveland, Dina, Moderna, Hedvig, ICA…) |
| Fack | Är du med i ett fackförbund och/eller a-kassa? Facket bär ofta inkomstförsäkring, gruppliv och rabatterade försäkringar som ingen minns. | Ja, förbund + a-kassa · Bara a-kassa · Bara förbund · Nej |
| Pension | Vet du vilket tjänstepensionsavtal du har? Avgör om Pensionsvalet, Collectum, Fora eller arbetsgivaren är rätt källa. | AKAP-KR/KAP-KL (kommun/region) · ITP (privat tjänsteman, Collectum) · SAF-LO (Fora) · Vet inte |
| Juridik | Finns något av detta? (flerval) Saknas de är det en lucka, inte ett fel. | Testamente · Framtidsfullmakt · Samboavtal/äktenskapsförord · Inget av dessa |

## Runda 4 – Vård, hushåll, digitalt

| header | fråga | alternativ |
|---|---|---|
| Vård | Har du pågående vårdkontakter eller privat vård med fakturor? Styr om 1177, högkostnadsskydd och privata vårdgivare ska läsas. | Regionvård via 1177 · Privat vårdgivare med fakturor · Tandläkare med betalplan · Ingen pågående |
| Hushållsavtal | Vilka löpande avtal har hushållet? (flerval) De flesta hittas i kontoutdraget; frågan är vilka *du* betalar. | El (nät + handel) · Bredband/mobil · Hemlarm/sophämtning/vatten · Gym/streaming/prenumerationer |
| Digitalt | Vilka plattformar drar pengar eller bär viktiga konton? (flerval) | Google/Apple (One, iCloud, appköp) · PlayStation/Xbox/Steam/Nintendo · Streaming (Netflix, Spotify, Disney+…) · AI-tjänster (Claude, ChatGPT…) |
| Barn | Har du barn med egna avtal? (flerval) | Förskola/skola (avgift, kö) · Barnförsäkring · Barnsparande · Inga barn |

## Runda 5 – Oro, mål och arbetssätt

Den här rundan styr rådgivningen och driften. Ställ den sist, när personen hunnit tänka.

| header | fråga | alternativ |
|---|---|---|
| Oro | Vad oroar dig mest just nu? Det hamnar överst i översikten. | Att något förfaller/inkasso · Att jag betalar för saker jag inte behöver · Pension och långsiktigt · Att jag inte vet vad som finns |
| Lagring | Var ska registret bo? Drive ger ark + dokument som triagen kan läsa. | Google Drive (rekommenderas) · Claude-projektets dokument · Båda (Drive är master) · Lokal mapp på datorn |
| Tempo | Hur vill du köra inloggningspassen? Ett helt första varv är 20–30 inloggningar. | Allt nu, pass för pass · 1–2 pass per dag · Ett pass i veckan · Bara upptäcktspasset nu, resten senare |
| Partner | Får vi läsa delade konton och din partners poster som rör dig? Vi lagrar svaret så att frågan inte ställs igen. | Ja, partnern vet och är okej med det · Bara mina egna, markera delade · Jag frågar partnern först |

## Efter rundorna

Skriv ett kort (prosa, slutsats först):

1. Vilka domäner som är aktiva och vilka som är avfärdade.
2. De fem upptäcktskällorna för Fas 2, med en mening var om *varför* just de (vad de räknar upp).
3. Uppskattat antal pass totalt och förslag på uppdelning enligt Tempo-svaret.
4. En chip: "Starta upptäcktspasset?" – Kör / Justera källorna / Pausa här (registret med intervjusvaren sparas ändå).

Skriv intervjusvaren till registret innan passet börjar – som rader med status `obekräftad`, källa `intervju <datum>`. Går passet snett finns intervjun ändå kvar.
