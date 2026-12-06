# Sunday 6 December 2026 — 37 stories in one image

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/akbar9696/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/akbar9696/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

One image that sums up the world's news of **Sunday 6 December 2026**:
37 stories, 7 regions, 19 fields, every one first reported on that day.
Each story carries its source and a certainty tag: OFFICIAL = an
authority's own word, REPORTED = carried by named outlets, CLAIM = one
side's word, unverified.

## How it is laid out

- **Top:** the four biggest stories — MI6 putting Russian war dead past
  600,000, SpaceX launching the NROL-132 spy satellites, China firing
  a water cannon at a Philippine vessel, and world leaders warning of
  "no clear exit" from the US–Iran war at the Doha Forum.
- **Middle:** ten pictured stories, numbered 1–10: Barça 4–1 Celta with
  Raphinha's 100th club goal, Brentford holding Man City, Forest 0–0
  Brighton, the Bali forum closing with a $194bn pipeline, Timor-Leste
  passing its 2027 budget, day two of the Doha Forum, Modi closing the
  police chiefs' summit, the last SEC title game ever (Georgia v
  Texas), the Abu Dhabi Grand Prix finale, and the Mushtaq Ali
  final (Baroda v Andhra).
- **Bottom:** twenty-three more stories listed by region in two columns,
  a "By the numbers" strip (600,000+, $194bn, 100, $2.568bn, 16th, 58),
  and a date-check strip that names twenty-four big stories left out on
  purpose because they were first reported on 2–5 December — the Fort
  Hood execution, the China tunnel fire, the Saudi missile intercept,
  the Kyiv strike, the F-16 down near Hormuz, Waltz as press secretary,
  the US jobs report, the RBI hike, the Tunisia boat sinking, and
  the NBA Cup quarter-finals, among others.

## The 37 stories

1. MI6: 600,000+ Russian troops killed in Ukraine · 2. SpaceX launches
spy satellites NROL-132 · 3. China fires water cannon at Philippine
vessel · 4. Leaders warn of "no clear exit" from the US–Iran war ·
5. Barça 4–1
Celta; Raphinha reaches 100 club goals · 6. Brentford hold Man City
1–1 · 7. Forest 0–0 Brighton · 8. Bali forum closes with a $194bn
pipeline · 9. Timor-Leste passes 2027 budget of $2.568bn · 10. Doha
Forum, day two: Yemen and Libya on the agenda · 11. Modi closes
police chiefs' summit, heads to Madurai · 12. SEC final: Georgia v
Texas, last title game · 13. F1 finale tonight: Hadjar on
maiden pole · 14. Mushtaq Ali final: Baroda v Andhra today · 15. NBA:
Pistons v Celtics in Cup quarter-final Game 2 today · 16. La Liga:
Villarreal 3–1 Sociedad; Rayo 2–1 Levante · 17. La Liga: Deportivo
win 2–1 at Racing · 18. Chess: Game 10 today; Sindarov leads Gukesh
5½–3½ · 19. Pakistan: 12th polio case of 2026 found in Bannu ·
20. Pakistan: Malala gives Rs750m for girls' education · 21. Pakistan:
Imran, Bushra £190m appeals heard on 9 Dec · 22. Pakistan: Bushra
Bibi refuses eye surgery in prison · 23. Iran: Hormuz "to stay shut
until US meets terms" · 24. Pakistan: Shehbaz offers Islamabad to
host Iran–US talks · 25. Iran: Shehbaz meets Pezeshkian at ECO talks
in Tehran · 26. Europe: EU, US "yet to agree" on Russia talks ·
27. Asia: Thailand, Cambodia set date for sea survey · 28. Iran:
President urges a fresh round of US talks · 29. India:
Mahaparinirvan Diwas: 71st Ambedkar anniversary · 30. India: Delhi
to get 400 new creche centres · 31. USA: Democrats seek Iran-war
leverage in shutdown talks · 32. India: Top court to hear
election-chief pleas on 8 Dec · 33. India: Modi to visit Canada
11–12 Dec for trade deal · 34. Qatar: Doha Forum closes with
workshops on Monday · 35. India: US reset chance after Democrat
midterm surge · 36. Europe: Tyne-Wear derby: Newcastle v Sunderland
today · 37. Qatar: Kuwait FM joins world leaders at Doha Forum.

## Sources

Reuters · AP · CNN · USA Today · SpaceX · Newswire · Caixin · QNC News ·
Dunya · VOV · Sky Sports · Khel Now · Sportradar · OneFootball · ANI ·
Jagran · New Kerala · Weekly Blitz · Arab Times · Ferz · Alfath — 6 Dec
2026 editions. Every story was verified against at least two sources
and first reported on 6 December 2026 in at least one time zone;
stories first reported on 2–5 December appear only in the date-check
strip as deliberately excluded.

## How it is built

- `generate.py` draws the 1024×1024 front page from scratch with
  Pillow (flat drawn pictograms, DejaVu type) and writes `entry.png`
  (206,847 bytes, sha256
  `50c4cd2394d44ec828d99a526c0ccb0501fb7b44a6d90e2f35f755f88585112a`).
  Deterministic: two runs produce byte-identical output.
- `main.py` (Python 3.13, standard library only) validates the PNG
  (magic bytes, IHDR + CRC, chunk walk, IEND trailer, 1024×1024,
  under 1 MiB, pinned sha256) and copies it to
  `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output/entry.png`).

## Run it

```sh
python3 generate.py            # rebuild entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # write out/entry.png
```

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards</sub>
