# AP Euro Brain Rot Study App

A loud, bright study app for AP European History, Chapters 11-21. Plain static site (HTML, CSS, vanilla JS), no build step, no backend. Progress lives in `localStorage`; use **Settings > Get sync code** to move it between devices.

Site (once Pages is on): https://kaydenkamberi.github.io/Ap-Euro/

## What's in it
- **Final Boss**: 130 questions (30 from Ch 21 + 10 each from Ch 11-20), fresh every run, pausable/resumable. **Mini Boss**: 30 questions (10 + 2 each).
- Every boss pick takes at least half its questions per chapter from the teacher-listed / main topics (`finalTopics`).
- Chapter quizzes are 25 questions max: up to 5 from the four closest earlier chapters (2, 1, 1, 1), skipping archived ones, and the rest random from that chapter.
- Lessons with highlighted term cards, textbook pictures, pixel-art icons, sounds (Web Audio, mute toggle), combos, confetti.
- Average bar with a 90% goal line, "Keep pushing" weak-chapter list, archive, sync codes.

## Files
- `index.html`, `css/style.css`, `js/*.js`: the app.
- `data/chapters.json`: chapter list, priorities, and config (`finalBoss`, `miniBoss` counts, weak-list seed).
- `data/chNN.json`: one file per chapter (`title`, `sections[]`, `terms[]`, `finalTopics[]`, `questions[]`). Each file is validated on load; a broken one is skipped without crashing the app.
- `img/chNN/`: pictures cropped from the PDFs. `pdfs/`: the source chapters (scans, no text layer).
- `tools/`: how the content was authored. `tools/src/chNN.py` holds lessons, terms and questions in compact Python; `python3 tools/build_data.py` regenerates and validates `data/*.json` (checks term links, 3+ questions per final topic, pool sizes). `tools/images/chNN.json` maps pictures to lesson sections.
- `BLOCKERS.md`: gaps found while building. **Read it before the final.**

## Adding a chapter next semester
1. Drop the PDF in `pdfs/`, add `data/chNN.json` (copy the shape of an existing one, or add `tools/src/chNN.py`).
2. Add one entry to `data/chapters.json`, and add its id to `config.finalBoss.chapters` (and counts if needed).
No code changes needed.

## Local preview
```bash
python3 -m http.server 8000
```
