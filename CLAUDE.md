# github-profil

Profil-README des GitHub-Kontos iTzPNDRA. Liegt im öffentlichen Repo iTzPNDRA/iTzPNDRA,
GitHub zeigt die README.md oben auf der Profilseite.

## Vokabular
src/        SVG-Quellen mit Platzhalter /*FONTS*/. Karten (card-*.svg) erzeugt build.py aus CARDS.
assets/     Fertige SVGs mit eingebetteten Schriften. Nie von Hand ändern, immer `python build.py`.
output      Branch, in den die Action snake.yml täglich snake-dark.svg und snake-light.svg schreibt.

## Wer entscheidet
Der Inhaber entscheidet, welche Projekte und Angaben öffentlich werden. Stand 2026-12-16:
nur öffentliche Repos (pinterest-mcp, Forks redamon und ARTEX), keine privaten Projekte nennen.

## Ablauf
1. src/ oder CARDS in build.py ändern.
2. `python build.py`, Vorschau prüfen (Animation: Endzustand muss ohne Animation sichtbar sein,
   nur `from`-Keyframes mit `both`/`backwards`).
3. Commit. Push nur, wenn der Inhaber es sagt: Push heißt öffentlich.

## Nicht
- E-Mail-Adresse, Klarnamen, Kundennamen oder private Repos ins Profil schreiben.
- Schriften oder Bilder von fremden Servern laden. Ausnahme: das Snake-SVG aus dem eigenen output-Branch.
- Emojis, erfundene Kennzahlen oder Skill-Prozentbalken.
