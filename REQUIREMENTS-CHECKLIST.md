# Requirements checklist

Checked against the original request and Phase 2 on 2026-12-22. `Done` means implemented and verified as stated; `Partial` and `Open` remain work.

| Requirement | Status | Evidence / limitation |
| --- | --- | --- |
| React, TypeScript, Vite, Tailwind, Framer Motion, Lucide | Done | `package.json`, `src/App.tsx`, production build |
| Static app, no sign-in or API keys | Done | Client-only source |
| Vite base `/MLCh4/` and correct favicon path | Done | `vite.config.ts`, `index.html`, local E2E |
| GitHub Actions build and Pages deployment | Partial | Workflow builds and deploys; previous run failed before Pages was enabled; new run must be checked |
| Arabic RTL and English scientific questions | Done | `index.html`, `src/App.tsx`, Playwright screenshots |
| Responsive layout and day/night theme | Partial | Mobile and desktop E2E screenshots; tablet and full accessibility audit pending |
| Robot, SVG, light motion | Partial | Sigmoid SVG, simple robot badge, Framer Motion page fade; detailed reaction states pending |
| Optional audio | Open | No audio controls implemented |
| Progress, XP, best, completed count in LocalStorage | Done | `src/App.tsx`, Playwright persistence test |
| 100 unique questions with requested type distribution | Done | `src/questions.ts`, Vitest count and uniqueness test |
| English question, Arabic translation, answer, explanation, hint | Done | Question schema and Vitest validation |
| Truly distinct interaction for matching and blank entry | Open | Current matching and blank records use option selection |
| Practice with hints and immediate feedback | Done | UI and E2E practice run |
| Exam with 20 random questions, 20-minute timeout, delayed feedback | Partial | Implemented; automatic timeout not covered by E2E |
| Speed with 10 questions and 15-second per-question timeout | Partial | Implemented; bonus points based on remaining time pending |
| Boss challenge | Partial | Hard question selection; bespoke multi-concept interaction pending |
| Mistakes review and retry | Done | Stored IDs and retry mode |
| Shuffle questions and options | Partial | Questions are shuffled; choices are rotated deterministically, not randomly per attempt |
| Sigmoid playground | Done | Interactive value, probability, class and plot |
| Decision boundary playground | Partial | Boundary slider and points; adding a point/classifying it pending |
| Cost simulator | Partial | Correct live natural-log cost and edge handling; cost curve pending |
| Confusion matrix playground | Partial | Four editable cells and live metrics; formula substitution pending |
| Spam Detective | Partial | Classification and metrics; mistake explanations and full matrix pending |
| Cross-validation visualizer | Done | Five selectable folds and illustrative scores/mean |
| Quick review and formula sheet | Partial | Key terms/formulas present; KaTeX, examples and memory aids pending |
| Detailed results and topic analysis | Partial | Score, counts, time, streak, per-topic bars, answer review; shareable image card pending |
| Achievements and levels | Open | XP and streak only |
| Unit tests and question validation | Done | `npm test`: 7 passing |
| E2E desktop/mobile, page errors and screenshots | Partial | `npm run test:e2e`: 2 passing; tablet and all buttons pending |
| Production build | Done | `npm run build` |
| Zero lint warnings | Open | `npm run lint` reports React warnings |
| Published URL reachable | Open | Must verify after new workflow run |
