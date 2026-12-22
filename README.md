# livsinventering

Skillen livsinventering. `SKILL.md` är huvudfilen; `VERSION` är numret som sparade kopior jämför sig mot.

Så här går en rättning ut:

1. Ändra filerna och höj numret både i `VERSION` och på versionsraden överst i `SKILL.md`.
2. Pusha till `main`.
3. En sparad skill hämtar `VERSION` högst en gång i veckan och föreslår den nya `SKILL.md` för användaren. Det kräver att repot är publikt.
4. Ändringar i `references/`, `assets/` och `scripts/` når bara fram när skill-filen (zip av mappen, döpt till `.skill`) sparas om hos användaren.

`SKILL.md` får vara högst 48 kB.
