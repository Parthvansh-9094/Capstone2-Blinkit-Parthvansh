# E4. AI-use log

I used Claude and Gemini for code debugging, first drafts, and wording refinement.

| Tool | Task | Prompt summary | What it got wrong | What I changed |
|---|---|---|---|---|
| Claude | Data cleaning, SQL, analysis pipeline | Guide me step by step from the brief | Python snippet omitted `pandas` import scope and threw a `NameError` | Double-checked in Google Colab and fixed the imports and SQLite connection |
| Claude | B3 table | Compute category-wise on-time rates | Rounded Ice Cream & Frozen to 83.08% instead of 83.07% | Corrected to 83.07% after verifying in pandas |
| Claude | B4 wording | Make my hypotheses read naturally | Phrasing felt generic and slightly unnatural | Edited and reframed the hypotheses in plain operational language |
| Claude | Dashboard, memo, explainer drafts | Draft sections from computed figures | Minor grammatical errors and vague phrasing | Rewrote unclear lines (e.g., clarified in E1 that exact root causes cannot be confirmed without rider, weather, and staffing records) |
| Gemini | Debugging & prose review (A4, B5, E1, E2) | Audit markdown files and improved wording | Suggested a few generic ops labels on the first pass | Kept only the edits that matched my exact dataset and rubric structure |

## Validation note
- **Sources:** Project brief and synthetic dataset generated from `make_data.py`.
- **AI Usage:** Initial code scaffolding, draft prose, and proofreading, as logged above.
- **Manual Checks:** Verified SQL and pandas agreement on overall (84.26%) and city compliance; confirmed Mumbai delivered orders (9,947), the 10.0-minute boundary count (173 orders), average delivery time (7.7 min), late order count (3,113), fastest valid delivery (2.6 min), and 95% confidence intervals.
- **Changes Made:** Fixed Python import issues, corrected the 83.07% category figure, tightened stakeholder actions in A4, humanized the B5 and E2 explanations.
- **Analysis Limits:** Synthetic four-week dataset with no rider-level, weather, or store-staffing records; bottleneck patterns overlap and represent hypotheses rather than proven causes.
