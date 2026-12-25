# Assay: LLM claim validation

> Assay checks the claims AI labs make when they launch a model (cheaper, faster, fewer tokens, higher benchmark scores) against independent measurement, and stamps each claim Hallmarked, Plated or Fool's gold. A World of AI product by planetAI LLP.

Page: https://world-of-ai.co.in/assay.html

## Who it is for
Anyone choosing between AI models who wants to know which launch claims held up: developers, AI buyers, analysts and journalists.

## How it works
- Each launch claim is compared with an independent measurement of the same thing.
- The verdict is the measured gain divided by the claimed gain. Hallmarked means the claim was delivered; Plated means part of it was; Fool's gold means it was not. A claim whose quality fell by 2 points or more is marked down. A gap inside normal measurement noise (about ±1.5 index points, ±2 benchmark points or ±5% for cost, speed and tokens) is stamped Too close, and a "leads" or "edges" claim needs a lead bigger than that noise.
- More than one source: where a second publisher measured the same claim, or an open feed covers it (the Epoch AI Capabilities Index, read daily under CC BY), Assay checks it there too. Sources that disagree beyond measurement noise make the claim Split, shown but not scored. A claim that quotes the very publisher it is checked against is scored once a different publisher or Assay's own test confirms it.
- Assay's own test: every week Assay asks the models it can reach through free API allowances 40 private questions it writes itself (maths, reading code, facts from a passage with trap questions, a long document, instructions), with fresh numbers every week, marked by rule. It checks only the direction of a claim, never speed or cost. It can settle a Split, caps a stamp at Plated when it clearly points the other way, and gives a claim with no outside data a stamp at half weight. Today it reaches Google's free Gemini models only; Anthropic and OpenAI have no free API allowance.
- Karat purity: each scored vendor claim counts the share of its promise delivered, up to 100%. The average, scaled to 24, is the karat score for a release or a lab, shown with the range normal measurement noise could move it. 24k means every claim was delivered in full. Assay's own stress tests, claims too close to call and claims that quote the same source they are checked against are shown but not scored.
- Each verdict shows how many independent publishers back it, an archived copy of each source where one exists, and whether a second person has checked it.
- A release watch reads OpenAI, Anthropic and Google release notes every morning at 09:00 IST. New models appear on the Release desk the day they ship; verdicts follow once claims are tested.
- A full audit report (PDF) follows every Monday and after each new release.
- The ledger data is public: https://github.com/pawan-maheshwari/assay

## What you can do on the page
See the newest releases at the top of the page, every verdict as a wall of tiles, compare labs by karat score (with how the latest launches moved each lab), swipe through releases, read the Release desk (with RSS), and bring your own API keys to run the test packs on your own tasks. Keys stay in the browser.

## Latest audits (22 December 2026)
- Claude Opus 5.6 (Anthropic, released 21 December 2026): 21k from 4 scored claims. 7 of 9 claims checked: 4 Hallmarked, 2 Plated, 1 too close to call. Confirmed: first place on the Artificial Analysis Intelligence Index (65), a 14-point gain over Opus 5.5 at medium effort, GPT-6.3 Astra's best score at about a quarter of the cost, and the Terminal-Bench 4.1 lead. Not confirmed: the Terminal-Bench-Science lead over GPT-6.3 Astra.
- Claude Sonnet 5.6 (Anthropic, released 21 December 2026): 0k from its one scored claim (the index claim quotes the same source, so it is shown but not scored). 2 of 4 claims checked: 1 Hallmarked, 1 Fool's gold. Confirmed: 49 against Sonnet 5.5's 28 on the Intelligence Index at medium effort. Not confirmed: the Terminal-Bench 4.1 edge over GPT-6.3 Astra.
- Lab standing (vendor claims only, from 25 December 2026): Anthropic 19k (range 17–20k), OpenAI 19k (16–21k), Google 16k (12–17k). Across 30 scored vendor claims, the industry average is 18k (15–19k).
- No other OpenAI or Google release since 19 December 2026 published claims that can be checked.
