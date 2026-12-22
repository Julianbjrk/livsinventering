# livsinventering

Skillen livsinventering. `SKILL.md` är huvudfilen; `VERSION` är numret som sparade kopior jämför sig mot.

Så här går en rättning ut:

1. Ändra filerna och höj numret både i `VERSION` och på versionsraden överst i `SKILL.md`.
2. Bygg om skill-filen: `sh scripts/packa.sh` (skriver `dist/livsinventering.skill`).
3. Pusha till `main`.
4. En sparad skill hämtar `VERSION` högst en gång i veckan och föreslår den nya `SKILL.md` för användaren. Det kräver att repot är publikt.
5. Ändringar i `references/`, `assets/` och `scripts/` når bara fram när skill-filen (zip av mappen, döpt till `.skill`) sparas om hos användaren.

`SKILL.md` får vara högst 48 kB och ska sluta med raden `<!-- slut på livsinventering -->`; sparade kopior vägrar en uppdatering som saknar den.

Första installationen: ladda ner `dist/livsinventering.skill` och spara den som skill i Claude. Då följer alla filer med.
