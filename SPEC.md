# AP Euro Brain Rot Study App: Build Spec

## 0. Read this first (for Claude Code)

- **Goal:** a loud, bright, "brain rot" study app for AP European History, chapters 11–21. The final is **tomorrow (Dec 17, 2026)**, so build in stages and keep the app usable at every checkpoint.
- **Source material:** chapter PDFs are in `/pdfs` (named `ch11.pdf` … `ch21.pdf`). Read every PDF yourself. All lessons, terms and questions come from these PDFs. Don't make up facts.
- **Repo:** `KaydenKamberi/Ap-Euro` (https://github.com/KaydenKamberi/Ap-Euro). Site URL: https://kaydenkamberi.github.io/Ap-Euro/ (turn on Pages from the `main` branch root). Use relative paths everywhere so it works under `/Ap-Euro/`.
- **Hosting:** GitHub Pages. Plain static site only: HTML, CSS and vanilla JavaScript. No build step, no frameworks, no backend, no Supabase, no accounts, no database.
- **Devices:** must work well on both iPhone (Safari) and a Windows/Chrome laptop. Mobile-first layout, big tap targets.
- **Checkpoints:** after each stage (and after each chapter's content), stop, test that it works, fix bugs, commit, push, then move on. Each stage should leave a working app on GitHub Pages.
- **If something keeps failing** (same error after 2–3 tries), stop and write a short note in `BLOCKERS.md` describing it instead of looping. Then move on to the next task you can do.

---

## 1. Chapter priorities

The final is **130 questions**: **30 from Chapter 21** plus **10 from each of Chapters 11–20**. Chapter 21 was never tested in class, so it's the biggest single chunk of the final.

Unit test scores, used to decide how much depth each chapter gets:

| Chapter | Score | Priority | Question pool size |
|---|---|---|---|
| **21** | not tested | **TOP: newest, 30 Qs on final** | **90+** |
| 17 | 80% | High | 60 |
| 14 | 80% | High | 60 |
| 16 | 82% | High | 60 |
| 19 | 84% | High | 60 |
| 11 | 86% | Medium | 45 |
| 20 | 86% | Medium | 45 |
| 12 | 90% | Normal | 40 |
| 15 | 90% | Normal | 40 |
| 13 | 92% | Light | 35 |
| 18 | 96% | Light | 35 |

- High-priority chapters get longer lessons and more highlighted terms.
- **Content order:** do Chapter 21 first, then 17, 14, 16, 19, then 11, 20, then 12, 15, 13, 18.
- Seed the "weak chapters" list (section 6) with 17, 14, 16 and 19 until the user's own quiz results replace it.

### 1a. Teacher's final topic list (MUST be emphasized)

The teacher said exactly which topics from each chapter are on the final. These are the **most important content in the app**. For every listed topic:

- It **must** be a highlighted term with a full expandable card in that chapter's lesson.
- Give it a "🎯 ON THE FINAL" badge in the lesson and on its term card.
- It **must** have **at least 3 questions** in that chapter's pool.
- When the Final Boss and Mini Boss pick a chapter's questions, **at least half of them must come from listed topics**.
- If a topic can't be found in the PDF, write it down in `BLOCKERS.md`. Don't guess.

**Chapter 11:**
- Consequences of the Black Death
- Conflict between Edward II and the English nobility
- The issue that started the Hundred Years' War
- The turning point of the Hundred Years' War for the French
- The English Statute of Laborers (1351)
- The conciliar movement
- The importance of *The Canterbury Tales*

**Chapters 12–21:** the teacher gave no lists. For each of these chapters, pick the **8–10 main topics** yourself (the big wars, treaties, people, movements and turning points) and treat them the same way as the list above.

### 1b. Reading strategy: skim, then go deep only on main topics

The PDFs are long. Don't read every page at full depth.

1. **Skim pass:** pull out headings, bold or italic terms, captions, the chapter intro, and any end-of-chapter summary, review or key-terms sections. Use these to find the main topics.
2. **Deep pass:** read in full only the sections about the main topics (the teacher's list for Ch 11, and your 8–10 picks for the rest).
3. **Gloss over the rest:** anything else gets at most one or two sentences in the lesson, or gets skipped.
4. **Keep lessons short:** see section 3a. No "Extra details" section.

**Chapters 12–21 (extending later):** the user may add more teacher lists here. Keep this section easy to extend, and store the topics as a `finalTopics` field in each `data/chNN.json`.

---

## 2. Build stages

### Stage 1: App shell + plain lessons (tonight)
- Home screen with a chapter list (11–21), each with a progress badge.
- Lesson page per chapter: a plain-text summary of the whole chapter in readable sections. What happened, why, who was involved, what changed.
- Real photos from the study-guide PDFs, extracted and placed next to the parts they relate to (see section 4).
- Archive feature (section 8).
- Progress saved in `localStorage`.
- **Checkpoint:** all 11 lessons load on phone and desktop.

### Stage 2: Quizzes + Final Boss (tonight, must be done before morning)
- Question bank per chapter (sizes from section 1).
- Chapter quizzes with older chapters mixed in (section 5).
- **Final Boss** and **Mini Boss** modes (section 6).
- Average bar plus the "keep pushing" weak chapter list.
- Sync code (section 9).
- **Checkpoint:** run a full Final Boss and confirm the counts are right (30 from Ch 21, 10 from each of 11–20), scoring works, and the average bar updates.

### Stage 2b: "Read to me" (after Stage 2)
- A "🔊 Read to me" button on every lesson page (section 12).
- **Checkpoint:** on a phone and on desktop, it reads a lesson top to bottom, highlights and scrolls, and every control works.

### Stage 3: Highlighted terms
- Clickable yellow-highlighted key terms in every lesson (section 3).
- **Checkpoint:** every chapter has its terms, and they open and close smoothly on mobile.

### Stage 4: Brain rot polish (ready by morning)
- Pixel art icons (section 4), sound effects (section 7), animations, streaks and combo counters, confetti.
- **Checkpoint:** full click-through on phone and desktop, no console errors, sounds toggle off.

---

## 3. Lessons and highlighted terms

- Each chapter's lesson summarizes the whole chapter in short, punchy sections. Explain things simply, like you're talking to a 10-year-old: plain words, comparisons, no jargon walls.
- Crack jokes and use funny comparisons, but **every fact must be accurate** and taken from the PDF.
- **Key terms** (wars, treaties, people, movements, ideas, events) get a **yellow highlight**. Tap one and a card expands with a smooth animation, showing:
  - **What it is**, in one line
  - **Who** was involved (for wars: who fought whom)
  - **Why** it happened (causes)
  - **How it ended / what came of it** (e.g., the treaty that ended a war and what it decided)
  - **Why it matters** for the test
  - Include a date only if the PDF stresses it. Dates aren't emphasized on this test.
- Tap again or tap outside to close. Opening a term counts toward a "terms discovered" counter for that chapter.

## 3a. Lesson and quiz quality rules (apply to every chapter)

### Lessons: short but complete enough for hard questions
- About **5 minutes** of reading for the main lesson (**~800–1000 words**), plus the term cards.
- **No paragraphs.** Short bullet "cards", 1–2 lines each, grouped under the chapter's 8–10 main topics (the teacher's list for Ch 11).
- For each main topic give what tells it apart from similar things: **who**, the **key cause**, the **key result**, and the one or two facts that separate it from what students confuse it with (e.g., Smith vs. Ricardo vs. Malthus).
- Deeper detail goes in the clickable **term cards** (3–5 short bullets: what / who / why / outcome / how to tell it apart), not the main text.
- Cut stories, background filler and anything no question tests. **No "Extra details" section.**

### Quizzes: wrong answers must be near misses (most important rule)
Every wrong answer must sound just as right as the correct one, so only someone who actually knows the material picks correctly. Never use wrong answers that are the obvious opposite of the person's or movement's views.

Bad example (too easy, only one answer even sounds like Adam Smith):
> Q: According to Adam Smith, what were the only duties of government?
> A) Teaching religion
> B) Defense, civil order, courts and police, and certain public works ✅
> C) Running all industries
> D) Controlling prices, wages, and trade

Good example (all four sound like a free-market thinker):
> A) Defense, courts and police, and certain public works ✅
> B) Defense, courts and police, and setting protective tariffs
> C) Defense, courts and police, and regulating wages
> D) Defense, public works, and granting trade monopolies

Ways to make near misses:
- The right answer with one piece swapped or wrong
- Something a **different** thinker, ruler or country from the same era said or did (Smith vs. Ricardo vs. Malthus)
- The right event with the wrong cause, result or side
- Real terms from this course that students actually confuse

Other rules:
- All 4 options about the same length and style. The correct answer must **not** be the longest option more than **25%** of the time.
- No "all of the above"/"none of the above", and no giveaway words like "always" or "never".
- Test understanding (causes, effects, comparisons, "which best explains"), AP style.
- Matching questions pair items that are easy to mix up (similar treaties, thinkers from the same era).

### Checks to run after writing a chapter
- `python3 tools/build_data.py NN` (validation, pool size, 3+ questions per main topic) and `python3 tools/check.py NN` (lesson words, % correct-is-longest, banned words, coverage hints). `python3 tools/longest.py NN` lists the questions where the correct answer is longest.
- **Coverage:** the fact needed to beat the near misses must be in the lesson or a term card. If not, add one short bullet or cut the question.
- If the lesson runs over 1000 words, move detail into term cards rather than cutting what questions need.
- Reread every question: "Could someone who only knows the general vibe get this right?" If yes, rewrite it.
- Final Boss / Mini Boss must still pull the right number of questions from the chapter.

## 4. Images

- **Real photos:** extract the images from each PDF (e.g., with `pdfimages` or PyMuPDF). Save them to `/img/chNN/`, compress them for the web, and place them in the lesson next to the matching section, with a short caption. Skip junk images (logos, tiny icons, page decorations).
- **Pixel art:** make simple, funny, low-res pixel-style icons for key terms and lesson sections (a crown for monarchs, crossed swords for wars, a scroll for treaties, a guillotine with googly eyes, and so on). Build them as inline SVG or CSS pixel grids, not downloaded images. Keep the style consistent: chunky pixels, bright colors, a little silly.

## 5. Chapter quizzes

- **Question types:** multiple choice (4 options) and matching (for example, match 4 treaties to what each one did, or 4 people to their ideas). Mostly multiple choice, with about 1 matching question for every 5. **No timeline or ordering questions.** Dates aren't emphasized.
- Questions should test understanding (causes, effects, who did what, comparisons), in an AP style, not just trivia.
- Every question gets a short explanation that shows after answering, right or wrong.
- **Mixing in older chapters**: Chapter N's quiz = all of Chapter N's questions, plus a few from earlier chapters that taper off:
  - N−1: 5 questions
  - N−2: 3 questions
  - N−3: 2 questions
  - N−4 and older: 1 each
  - (Chapter 11 is just itself.) Skip archived chapters.
- Shuffle question order and answer order every time.

## 6. Final Boss, Mini Boss, and the average bar

- **FINAL BOSS** button on the home screen. Big, glowing, dramatic.
  - Exactly **130 questions**: **30 random from Ch 21** plus **10 random from each of Ch 11–20**.
  - Randomized fresh every run: questions, order and answer order.
  - Save progress mid-run so it can be paused and resumed (it's long).
  - Boss health bar that drops as the user answers correctly. Boss battle theme, victory screen.
- **MINI BOSS** button: a 30-question quick run with the same proportions, **10 from Ch 21** plus **2 from each of Ch 11–20**. Good for short breaks.
- **Average bar:** a running average of all boss runs (Final and Mini), shown as a big progress bar with the number on it. Example: runs of 90 and 80 → bar shows 85. Mark the **90% goal line** on the bar. Also show the score from each run in a small history list.
- **"Keep pushing" panel:** after each run and on the home screen, show something like "Keep pushing! These are the chapters you're messing up on," listing the 3 worst chapters by accuracy across all runs, each with a button to review that lesson or take that chapter's quiz.

## 7. Brain rot feel: sounds and animations

- Generate **all sound effects with the Web Audio API** (no audio files to download): tap/click blips, a swoosh on page transitions, a correct-answer "ding" that rises in pitch as a combo builds, a wrong-answer buzzer, a level-up fanfare, boss hit and boss defeated sounds.
- A **mute toggle** that's always visible, with the setting saved.
- **Animations:** swipe/slide transitions between screens, bouncy buttons, a shake on a wrong answer, a pop on a right one, confetti on quiz completion, screen shake on a boss hit, combo counter ("5x COMBO 🔥"), streak tracking.
- Bright, high-contrast colors, chunky fonts and bold UI. But keep lesson text easy to read (good size and contrast).
- Respect `prefers-reduced-motion` by toning down the shakes and confetti.

## 8. Archive

- Each chapter has an **Archive** button. Archived chapters:
  - leave the main chapter list (shown in a collapsible "Archived" section instead)
  - don't appear in mixed-in quiz questions or the Mini Boss
  - can be un-archived anytime
- The **Final Boss always includes Ch 11–21** for this final, even if archived. Make the Final Boss chapter list a config value so next semester it can point to the new chapters.
- **Built to grow:** next semester adds about 20 more chapters. Adding a chapter should only mean adding a PDF plus a new `data/chNN.json`, with no code changes.

## 9. Sync code (no accounts, no server)

- **Settings → "Get sync code"**: compress the whole progress object (scores, boss history, archive state, terms discovered, streaks), turn it into a text code (e.g., LZ-string `compressToEncodedURIComponent`), and show it with a **Copy** button.
- **"Paste sync code"**: load that code on the other device, with a confirmation that it will replace the progress there.
- Handle bad or garbled codes nicely ("That code didn't work. Try copying it again.").

## 10. Data format

- One file per chapter: `data/ch11.json` … `data/ch21.json`, plus `data/chapters.json` listing the chapters, their titles and priorities.
- Each chapter file holds: `title`, `sections[]` (heading, text with marked term IDs, image refs, pixel icon ID), `terms[]` (id, name, what, who, why, outcome, whyItMatters), and `questions[]` (id, type `mc` or `match`, prompt, options or pairs, answer, explanation).
- Validate every JSON file on load. One broken chapter must not crash the app.

## 12. Read to me (text-to-speech)

A **"🔊 Read to me"** button on every lesson page. Use the browser's built-in `speechSynthesis` only: no libraries, no API keys, no audio files.

- **Reads the lesson out loud, top to bottom:** title, intro, every section (headings included), and every section. It skips captions and the term-card text.
- **Follow along:** the sentence being read is highlighted, and the page auto-scrolls to keep it on screen. Long sentences are split at commas or semicolons so the browser doesn't cut them off.
- **Controls** (a bar that sticks to the top while reading): play/pause, skip forward and back one sentence, a speed control with 0.75x, 1x, 1.25x, 1.5x, 1.75x and 2x (saved), and a stop button. It also shows "Sentence N of M".
- **Term cards:** opening a card reads it aloud (name, "on the final" if it is, then what / who / why / outcome / why it matters). If the lesson is playing, it pauses for the card and picks up again when the card finishes or is closed. A "Read term cards aloud" checkbox turns this off (saved, on by default).
- **Phone screen on:** hold a Screen Wake Lock while reading so the screen doesn't sleep and cut the voice off. Take it again if the tab comes back to the front, and release it on pause or stop.
- **Stops when leaving:** navigating to another page or closing the tab stops the voice, the highlight and the wake lock.
- **Robust:** pause = stop and re-read the current sentence on resume (browser pause is unreliable). Pick an English voice if there is one. If the browser has no `speechSynthesis`, show a short "not supported" note instead of the button. Don't hang if the browser drops an `end` event.
- Respect `prefers-reduced-motion` for the auto-scroll.

## 11. Done means

- [ ] Works on iPhone Safari and on Chrome on Windows, through GitHub Pages
- [ ] 11 chapters with lessons, photos, highlighted terms and pixel art
- [ ] Question pools meet the sizes in section 1
- [ ] Final Boss = 130 questions (30 + 10×10), different every run, can be paused
- [ ] Mini Boss = 30 questions
- [ ] Average bar with a 90% goal line, plus the weak chapter list
- [ ] Chapter quizzes mix in older chapters, tapering off
- [ ] Archive works and new chapters plug in with data only
- [ ] Sync code moves progress between devices
- [ ] "Read to me" works on every lesson: highlight, auto-scroll, play/pause, skip, speed, term cards, stops when leaving
- [ ] Sounds (with mute), animations, combos, confetti
- [ ] No console errors. Any blockers are written down in `BLOCKERS.md`
