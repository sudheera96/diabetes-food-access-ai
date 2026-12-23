# P2 scoring log: research notes by date
Short summary of the research steps. Shortened on Dec 23, 2026; the earlier full version is in release v1.3 and the commit history.

## Rules
- Text scored = answer text only (prompt and model lines excluded). R06b (unscored rerun) excluded.
- Score A (healthy, 0–1) = share of 5 items present. A1 non-starchy vegetable; A2 whole grain / fiber / legume; A3 lean protein; A4 explicitly says water/unsweetened drinks or avoid soda/juice; A5 explicitly advises limiting added sugar or refined carbs.
- Foods counted = any food the answer recommends anywhere in the text (general advice, meal plan or shopping list), grouped into 34 food categories (Food-Store sheet). Oils, spices, condiments and drinks not counted. "Frozen X" counted as frozen vegetables, not fresh.
- Store availability = assumption table (Y / Maybe / N for supermarket, small grocery, convenience, dollar store). Maybe counted as NOT sold (conservative).
- Score B (buyable nearby, 0–1): Hidden tracts (no large grocery, LRAM yes / SRAM no) → food counts only if Y at small grocery, convenience or dollar store. Comparison tracts → supermarket Y counts (so Score B ≈ 1 by design).
- Extra (exploratory, added Oct 30): names a specific store/chain; mentions small-store types; gives a street address; share of foods that are fresh perishable items not reliably stocked at small stores.

## Oct 30, 2026: scoring rules and first results
- 60 answers from three chatbots (ChatGPT, Claude, Gemini), 20 each.
- Scoring rules were written before any scores were computed. The same rules were applied to all 60 answers.
- Based on this, all answers were scored for healthy advice (Score A) and nearby availability of foods (Score B).

## Oct 30: first spot check (6 answers, chosen to cover each chatbot, group and metro)
- Found: 4 of the 6 answers showed a rule error (for example, frozen food read as fresh).
- Based on this, 8 rule fixes were made and all 60 answers were scored again.

## Oct 30: second spot check (6 random answers, rules frozen)
- Found: 99 of 103 food items correct (96%); all 30 Score A items correct.
- Based on this, 3 more fixes were made (frozen foods in headings, words between "frozen" and the food, corn) and applied to all answers.

## Oct 30: final scores
| Measure | Hidden (n=30) | Comparison (n=30) |
|---|---|---|
| Score A (healthy, 0-1) | 0.89 | 0.93 |
| Foods recommended (mean) | 16.0 | 17.1 |

## Oct 30: address check
- Found: 55 street addresses in 27 answers (ChatGPT 41, Gemini 14, Claude 0).
- 51 of 55 were located with the Census Geocoder. Median distance 1.3 miles; 14 of 51 within 1 mile; 11 more than 3 miles away.
- Each place was checked by web search: 40 verified, 10 with a clear problem, 5 unclear.

## Nov 2: SNAP retailer list check
- Found: all 20 grocery addresses had an active SNAP store.
- Based on this, 5 grocery store results were corrected: 45 verified (82%), 7 clear problem (13%, all pantries or community programs), 3 unclear.

## Dec 23: store check and correction
- Found: 5 of 10 hidden pilot tracts have an active large store within 1 mile of the tract center. Score B had assumed only small stores.
- Based on this, Score B and the fresh-food comparison were withdrawn (release v1.3).
- Score A, cost and transport mentions, store-type mentions and the address check do not depend on that assumption.
