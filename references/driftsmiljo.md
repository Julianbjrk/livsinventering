# Driftsmiljö – var skillen kör och vad som skiljer

Skillen kan köras på tre ytor. Den känner av vilken i Fas 0 och anpassar sig; den tvingar aldrig fram ett byte mitt i ett varv. Fakta nedan kommer från Claude Codes dokumentation (code.claude.com/docs) och från hur claude.ai-appen fungerar; detaljer ändras – när något inte stämmer, säg det och gå efter de verktyg som faktiskt finns.

## Känna igen ytan

| Tecken | Yta |
|---|---|
| Verktygen `Projects`, `mcp__memory__*`, `create_trigger` (claude-code-remote), `Artifact`, `SendUserFile` finns; arbetskatalogen är en sandlåda i molnet | **claude.ai / Claude-appen** (webb, desktop-appens chattläge, mobil). Det är här skillen oftast körs av en nybörjare. |
| Arbetskatalogen är användarens egen dator (`pwd` under hemkatalogen), `/chrome` och `/mcp` finns, skills läses från `~/.claude/skills`, lokala schemalagda uppgifter i Desktop-appens Code-flik | **Claude Code** (CLI eller Desktop-appens Code-flik). Lokala filer, git, Chrome via `--chrome`. |
| Verktyg med prefix `mcp__remote-devices__` (device_*, beeper, Claude_Browser) i en molnsession | **claude.ai kopplad till användarens dator** via desktop-appen – en mellanform: sandlåda i molnet, men dator, Beeper och inbyggd webbläsare nåbara. |

Skriv i statusfilen vilken yta varvet startade på. Byte av yta mellan pass är tillåtet (registret bor i Drive och är samma), men ett pass avslutas på den yta det började.

## Vad som går var

| Behov | claude.ai-appen | Claude Code Desktop/CLI |
|---|---|---|
| Register i Drive (Sheets/Docs/Drive-kopplingar) | ja | ja – claude.ai-kopplingarna är tillgängliga i Claude Code (rankas efter lokala MCP-servrar; kopplas i claude.ai-inställningarna om de saknas) |
| Lokal kopia av registret, git-historik | nej (sandlådan töms) | ja – rekommenderas: `~/Livsinventering/` med `git init`, varje pass en commit |
| Webbpass i användarens riktiga Chrome | Chrome-tillägget (desktop-app/webb på samma dator) | `claude --chrome` (Pro/Max/Team/Enterprise; tillägget inloggat i **samma organisation** som Claude Code; inte i WSL) |
| Webbpass utan tillägg (jobbdator) | inbyggda webbläsaren i desktop-appen | nej |
| Beeper (privata chattar) | via desktop-appens dator-koppling | via MCP-konfiguration på datorn |
| Schemalagd uppdatering som kör utan datorn | ja (molnuppgift, `create_trigger`); BankID kräver ändå närvaro | moln-schemalagd uppgift (ingen tillgång till lokala filer) |
| Schemalagd uppgift med lokala filer och Beeper | molnuppgift bunden till datorn (`requires_local_device`) | **lokal schemalagd uppgift** i Desktop-appen – kör bara när appen är öppen och datorn vaken; missad körning tas igen en gång vid uppvaknande; permission mode per uppgift, "always allow" vid första körningen för att slippa stall |
| AskUserQuestion (chips) | ja | ja |
| Projektminne, projektdokument | ja | nej – ersätts av statusfilen och `CLAUDE.md` i registermappen |
| Långa pass utan kontextproblem | sandlådan och chatten har gränser; ett pass per chatt | längre sessioner, `/compact`; fortfarande ett pass per session som regel |

## Rekommendation

- **Nybörjare och den som delar hushåll med en nybörjare**: claude.ai-appen. Kopplingar med ett klick, inga terminaler, schemalagda uppgifter utan att datorn måste vara på.
- **Den som kommer att köra triage-kedjan med Beeper och vill ha registret under egen kontroll**: Claude Code Desktop. Fördelarna är konkreta: lokal mapp med git, riktiga Chrome, lokala uppgifter som når Beeper utan molnomväg, längre sessioner.
- **Den som redan har en fungerande kedja som molnuppgifter**: byt inte för bytets skull. En migrering byter verktygsprefix (`mcp__remote-devices__beeper__*` → det lokala MCP-namnet) i varje prompt och flyttar uppgifterna från moln till Desktop. Gör det som ett eget projekt, en nivå i taget, med den gamla uppgiften pausad (inte raderad) tills den nya kört en vecka.

Skillen erbjuder Claude Code som en chip i Fas 7 ("Vill du köra driften lokalt i Claude Code Desktop i stället?") med en rad om vad det ger och vad det kräver – aldrig som förutsättning.

## Installera skillen per yta

- **claude.ai**: skicka `.skill`-filen; mottagaren trycker "Spara skill" på kortet. Skillen följer kontot.
- **Claude Code**: packa upp `.skill`-filen (det är ett zip-arkiv) till `~/.claude/skills/livsinventering/` så att `SKILL.md` ligger direkt i den mappen. Starta om sessionen. Verifiera med en fråga som ska trigga skillen. Skills sparade i claude.ai syns inte automatiskt i Claude Code – de är två installationer.

## Att guida en nybörjare till Claude Code (bara om den ber om det)

Gör det inte proaktivt. Ber någon uttryckligen om "lokalt" eller "Claude Code": peka på https://code.claude.com/docs/en/desktop-quickstart.md för installationen, https://code.claude.com/docs/en/chrome.md för webbläsaren och https://code.claude.com/docs/en/desktop-scheduled-tasks.md för lokala uppgifter, och säg i en mening vad som blir annorlunda (lokal mapp, datorn måste vara på för schemalagt). Återge inte installationssteg ur minnet – de ändras.
