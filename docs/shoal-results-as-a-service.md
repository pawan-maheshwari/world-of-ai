# Shoal as Results as a Service: council analysis and requirements

Author: Pawan Maheshwari, planetAI LLP. Drafted 21 Dec 2026 with Claude, using the
Deep Devil council (five advisors) and the `pricing` skill from
`coreyhaines31/marketingskills`. Prices below are starting bets to learn from, not
market data.

---

## 1. Council summary

Shoal should not sell "your startup will succeed". Nobody can observe that outcome in
time, attribute it to Shoal, or write it into a contract, and those three conditions are
what make outcome pricing work [1]. Synthetic audiences are also not yet a substitute for
real people: one 2026 study found willingness-to-pay errors of 56% to 106% depending on
how the model was prompted [5] (emerging evidence). Shoal can sell a result it does
control: a **decision-ready brief** that passes five visible quality gates, with three
**predictions the customer checks against reality** in their own systems. The customer
pays only for briefs that pass the gates and that they accept, and Shoal publishes its
own hit rate from those reality checks. That answers the main buyer objection to outcome
pricing, a vendor "grading their own homework" [2], and it turns Shoal's DISHA and
AIShorts runs into the first entries of a track record.

## 2. Advisor perspectives

**Contrarian.** Outcome pricing is the exception, not the trend: about 10% of hybrid AI
meters in Bain's look at about 200 B2B SaaS companies are outcome-based, and nearly all of
those are in customer support (established fact for that sample) [1]. Buyers distrust
vendor-defined outcomes, worry about forecasting spend, and say "AI systems don't answer
the same way twice" (expert opinion) [2]. Shoal's own footer says reruns differ. So a
promise like "pay per validated idea" would invite disputes. The honest unit is narrower:
a brief that meets published gates. The evidence on synthetic audiences cuts both ways:
one method reached 90% of human test-retest reliability, but in a single product
category from one company [6]; another study found large willingness-to-pay errors [5].
Neither supports selling predictions as facts.

**First principles.** What does a founder or product team actually buy? A decision (go,
fix, pivot, stop) made faster and cheaper than a research round, plus the evidence behind
it. What can Shoal verify by itself? Only its own process: whether the audience was a
live model or templates, whether every group spoke, whether the signal is stable across
reruns, whether the objections came with tests. What only the customer can verify is
whether the predictions held. Build the product on exactly that split.

**Expansionist.** Every closed reality check is a labelled data point: "Shoal said X,
reality said Y". Collected across runs, that is a calibration record no template tool
has, and the asset that makes Shoal investable. Intercom shows the path: it moved its
metric from "resolutions" to a broader "outcome" once the unit was trusted, reporting a
76% average resolution rate (vendor-reported) [3]. Zendesk now verifies each billable
resolution with a separate evaluation model (reported) [4]. Shoal's equivalent is an
independent gate check today and a portfolio ledger for incubators and corporate
innovation teams next. The same loop also generates the "evidence from real users" the
Championship's Masterclass 4 asks entrants to pitch with [8].

**Outsider.** A non-expert asks two things: "What exactly do I get?" and "What if it's
wrong?" The answer must fit on one card: a decision in plain words, five ticks that say
why it is trustworthy, a price that is zero if a tick is missing, and a guarantee: if
Shoal's calls fail reality more often than they hold, the next brief is free. Also: "Who
sees my idea?" The ledger must stay in the browser, and the brief only goes to the AI
provider the user chose.

**Executor.** Ship the result layer inside `shoal.html` now (no payments, so Shoal stays
free and pre-commercial, as the Championship expects [9]). Then rerun DISHA and AIShorts
with a live audience on the fixed pages and log the first reality checks from their own
analytics before the 4 Jan 2027 entry deadline [8].

## 3. Where the council disagrees

The Expansionist wants a success fee (share of measured uplift, such as sign-up rate);
the Contrarian says attribution will be disputed [1][2]. Resolution: no success fee in v1.
Uplift is shown as a before/after comparison the customer measures, and it feeds the hit
rate and guarantee, not the bill.

---

## 4. Case study: the DISHA and AIShorts runs (7 Dec 2026)

Both runs used Shoal's website mode on Pawan's own sites.

| | DISHA Career Lab | AIShorts |
|---|---|---|
| Shoal's reading | 14% of visitor agents would sign up, buy or try | Swarm signal 60/100 |
| Objections raised | Price hidden, unclear offer, privacy worry, weak trust, clutter | Unclear offer, loading placeholders, clutter and trust, privacy, price, interface guideline issues |
| What changed | DISHA PR #5, merged 7 Dec: live price in the comparison chart, "What you get" panel, privacy promise, PlanetAI LLP + GSTIN and support line, hero strip removed [10] | AIShorts PR #35 ("round 2"), merged 7 Dec: outcome-first promise bar, static top 5 in HTML, side products moved to a menu, trust strip, support modal wording, accessibility fixes [11] |
| Re-measured after the fix? | No | No |

What the runs taught about Shoal itself (fixed in World of AI PR #26 and #27 [12]):

1. JavaScript-built pages were read as "Loading…", so agents judged an empty page.
2. The "live" AI audience silently fell back to templates under rate limits, and the
   report still said "Live".
3. The signal barely moved, because posts did not persuade readers.
4. A false "No AI key yet" box showed even with a key.

**What the case study proves:** Shoal finds concrete, fixable objections fast, and both
sites shipped fixes the same day. **What it does not prove yet:** that the fixes moved
real behaviour, or that Shoal's numbers track reality. That gap is exactly what Results
as a Service closes.

## 5. Enhancements before a wider user base

Ranked by what the two runs exposed.

| # | Enhancement | Why (from the runs) | Status |
|---|---|---|---|
| 1 | **Evidence grade gate**: a brief is billable only if the live model wrote ≥90% of posts | Template runs were once labelled "Live" | In this PR |
| 2 | **Readable-input gate**: ≥250 readable words for a site, ≥40 words for an idea brief | DISHA was read as "Loading…" | In this PR (uses PR #26's word count) |
| 3 | **Stability gate**: 3 live AI reruns must stay within 15 points (was 8 opinion-model reruns until 23 Dec 2026) | Flat or noisy signals look decisive when they are not | In this PR |
| 4 | **Before/after comparison** in the ledger for the same site or idea | Neither DISHA nor AIShorts was re-measured after the fix | In this PR |
| 5 | **Reality checks + hit rate** the customer enters from their own analytics | No proof yet that simulated reactions match real ones | In this PR |
| 6 | **Local-only data and plain privacy note** | Championship requires protecting personal and confidential data [9]; briefs are often unreleased ideas | In this PR (ledger never leaves the browser) |
| 7 | Rate-limit budget shown before a run (calls, time, cost) | Live runs stalled on free-tier limits | Next |
| 8 | Result card in the PDF and copied report | Reports are shared with co-founders and mentors | Next |
| 9 | Portfolio view for incubators (many ideas, one ledger, export) | Outcome Partner plan | Next |
| 10 | Server-side gate verification and payment | Only needed once someone pays | After the Championship |

## 6. Requirements

### 6.1 What a customer pays for (the result unit)

**A Decision Brief**: one simulation run that passes all five gates, has a plain-words
decision, and lists three predictions to check. The customer pays only if all gates pass
**and** they accept the brief. Anything else is a free rehearsal.

Decisions (idea mode / website mode), from the signal and its 8-rerun range:

| Rule | Idea mode | Website mode |
|---|---|---|
| Lowest rerun ≥ 55 | Go: build the next step | Ship it |
| Signal ≥ 50 | Go with conditions: answer the top objection first | Ship after fixing the top objection |
| Highest rerun ≥ 45 | Pivot test: change one lever and rerun | Fix and retest |
| Otherwise | Rework or stop | Rethink the page |

### 6.2 The five gates (Shoal verifies these itself)

| Gate | Pass rule |
|---|---|
| Live evidence | Live AI audience wrote ≥90% of agent posts |
| Readable input | Idea brief ≥40 words, or site ≥250 readable words |
| Every group heard | Each of the six paying groups posted at least once |
| Stable signal | 3 live AI reruns (the AI asked again for each speaking agent's final view) within 15 points; opinion-model reruns alone no longer pass (changed 23 Dec 2026) |
| Actionable | ≥3 rounds, ≥2 objections and ≥2 experiments in the report |

### 6.3 How results are measured (the customer verifies these)

Each brief carries three predictions:

1. The top objection real people raise will be the one Shoal named.
2. The warmest group in Shoal will respond first in reality.
3. Direction: real interest lands above the customer's own target (idea mode, if the
   signal is ≥50) or below it; in website mode, the real sign-up or conversion rate rises
   after the fixes.

The customer marks each Held (1), Partly (0.5) or Did not hold (0), with an optional
note of the real number. **Hit rate** = average over all closed checks. Shown on the page,
in the ledger, and as the guarantee trigger.

### 6.4 Pricing (from the pricing skill: value metric = accepted decisions; hybrid model)

Starting bets, editable on the page, in USD. No payment is taken.

| Plan | Price | For |
|---|---|---|
| Rehearse | Free | Unlimited runs; no gates, no guarantee |
| Decision Brief | $99 per accepted brief | Founders, product owners |
| Outcome Partner | $490 per quarter + $49 per accepted brief | Incubators, accelerators, innovation teams |

- Price sits between the next best alternative (a research round the customer would
  otherwise run) and the value of a faster decision; it is not cost-based [7].
- Avoid the "$9 trap": low prices attract users who would never pay a real price [7].
- **Accuracy guarantee:** once 5 or more checks are closed, if the hit rate is below 50%,
  the next brief is free.
- No success fee in v1 (see section 3).

### 6.5 Reporting

- Result card per run: decision, grade, gates, price owed, predictions.
- Results ledger (browser only): date, idea or site, decision, grade, signal and change
  since the first run of the same idea or site, status (accepted / not decision-ready),
  three reality checks, amount.
- Summary tiles: briefs delivered, amount billable, checks closed, hit rate, guarantee.
- Export: copy as CSV.

### 6.6 Acceptance criteria

1. After any run, the result card updates without a page reload.
2. The instant offline demo run shows "Free rehearsal" with the live-evidence gate failed.
3. A billable brief shows $99 (or the edited price) and nothing is charged.
4. Saving, accepting, declining and reality checks persist across reloads in the same
   browser and are cleared by "Clear ledger".
5. Two runs of the same site show the signal change in the ledger.
6. Works at phone width; keyboard and screen-reader labels on all controls; light and
   dark themes.

### 6.7 Non-goals

Payments, accounts, server storage, success fees, any claim that Shoal forecasts market
outcomes.

---

## 7. Championship fit (Create AI Agents Championship 2027, Business category)

I could not open the Digital Academy page or the Submission Guide: both sit behind
Pawan's Howspace login. This review uses the Championship team's emails of 14 and 21 Dec
2026 [8] and a public rules summary [9]; check the Submission Guide's judging criteria
before submitting.

| Requirement | Shoal today | Gap and action |
|---|---|---|
| Working AI agent prototype [8] | Live on world-of-ai.co.in; multi-agent run, report agent, Q&A | Live audience needs a key; make sure a judge can run it (Claude inside the app, or a free Groq/Gemini key with clear steps) |
| Pitch deck, 2-min demo video, 6-min pitch video including the demo [8] | None yet | Build after the reruns so the deck carries real evidence |
| One category per idea [8] | Business fits best | Enter Shoal once, in Business. Range Studio is a separate entry |
| Original, not copied from an existing repository [9] | Own code, inspired by the MiroFish concept | Say "inspired by" plainly in the deck; do not imply affiliation |
| Idea, prototype or early MVP, not fully commercialised [9] | Free, no payments | This PR keeps it that way: pricing is shown as a model only |
| Protects personal and confidential data [9] | Keys and ledger in the browser; brief goes to the chosen AI provider; site text fetched through public reader proxies | Privacy note added in this PR; mention it in the deck |
| Finalists show a fully functional agent live (Dubai, 6 May 2027) [8][9] | Depends on provider limits | Enhancement 7 (rate-limit budget) before the semi-final |
| Evidence from real users (Workshop 3, Masterclass 4) [8] | Two runs, fixes shipped, no re-measurement | The reruns and reality checks in the action plan |

Key dates [8]: Masterclass 4 "Turn Your Evidence Into a Pitch", Mon 21 Dec, 3–5 PM GST;
Live Q&A Tue 22 Dec; Mentor Circle closes 29 Dec; submissions close 4 Jan 2027,
11:59 PM GST.

## 8. Executor's action plan

- **Next step:** review and merge this PR. Owner: Pawan. Deadline: Tue 22 Dec. Time:
  20 minutes.
- **Re-measure:** rerun DISHA and AIShorts with a live audience on the fixed pages and
  save both to the ledger. Owner: Pawan (or Claude on his yes). Deadline: Wed 23 Dec.
  Done when the ledger shows the signal change for each site.
- **Close the loop:** mark each prediction from DISHA sign-ups and AIShorts subscriptions
  since 7 Dec, read from their own analytics. Owner: Pawan. Deadline: Sun 27 Dec.
- **Mentor check:** book one Mentor Circle session on the pricing and the gates.
  Owner: Pawan. Deadline: before it closes on 29 Dec.
- **Entry:** deck, 2-min demo and 6-min pitch built on the case study and hit rate.
  Owner: Pawan, with Claude drafting. Deadline: Sat 2 Jan; submit Sun 3 Jan, a day early.

## 9. Sources

1. Eric Maltiel and Josh Sandberg, "AI pricing: A reality check on effort, usage and
   outcomes", Bain & Company, 10 Aug 2026.
   https://www.bain.com/insights/ai-pricing-a-reality-check-on-effort-usage-and-outcomes/
2. Grant Gross, "IT leaders aren't sold on outcome-based software pricing", CIO,
   23 Nov 2026.
   https://cio.com/article/4249850/it-leaders-arent-sold-on-outcome-based-software-pricing.html
3. Darragh Curran, "From resolutions to outcomes: Evolving how Fin delivers value",
   Intercom, 12 Mar 2026.
   https://intercom.com/blog/from-resolutions-to-outcomes-evolving-how-fin-delivers-value
4. Craig Hale, "Zendesk links AI pricing to verified resolution outcomes", TechRadar,
   22 May 2026.
   https://www.techradar.com/pro/zendesk-links-ai-pricing-to-verified-resolution-outcomes
5. "Can LLMs Serve as Synthetic Respondents for Consumer Demand Estimation?", NeurIPS
   2026. https://neurips.cc/virtual/2026/169654
6. Benjamin F. Maier et al., "LLMs Reproduce Human Purchase Intent via Semantic
   Similarity Elicitation of Likert Ratings", arXiv:2510.08338, Oct 2025 (reaches 90% of
   human test-retest reliability on 57 personal-care surveys; one company, one category).
   https://arxiv.org/abs/2510.08338
7. Corey Haines, `pricing` skill and `references/pricing-models.md`, marketingskills.
   https://github.com/coreyhaines31/marketingskills
8. Create AI Agents Championship team (Dubai Chamber of Digital Economy), participant
   emails of 14 Dec and 21 Dec 2026 (private).
9. "Create AI Agents Championship 2027", Startup Grants India (public rules summary).
   https://www.startupgrantsindia.com/create-ai-agents-championship-2027
10. DISHA Career Lab PR #5, "Homepage fixes from Shoal visitor feedback", merged
    7 Dec 2026.
11. AIShorts PR #35, "Shoal round 2: fix front-page gaps from the 7 Dec swarm report",
    merged 7 Dec 2026.
12. World of AI PR #26 and #27, Shoal fixes, merged 7 Dec 2026.

---

## 10. Update, 21 Dec 2026: due diligence before the crowd speaks

Pawan's feedback on the live page: agents repeated the same points with only the brand
name and price swapped, did no due diligence on the product (ingredients, peers, the
brand's key qualities), and ran one fixed plan on every site. Also, on phones the
"Experiments to run next" and "Riskiest assumptions" cards sat side by side.

Built with two skills Pawan chose: `competitor-analysis` (phuryn/pm-skills) and
`usability-test-plan` (owl-listener/designer-skills).

- **New pipeline step, Research and plan,** between building the graph and spawning
  agents. In website mode Shoal reads up to three more pages of the same site (product,
  ingredients or about, pricing or FAQ) through the same readers it already uses.
- **ResearchAgent (live model):** intent (offer, audience, job, business model); up to 5
  peers with price level, one strength and one weakness each (from the model's own
  knowledge, labelled unverified); claims marked "evidence shown" or "not shown"; product
  facts as stated on the pages; what a buyer still needs to check; 3–5 research questions;
  6–9 test tasks, each tied to one audience group with a success criterion; and a
  screening profile per group that becomes the agents' persona.
- **Each agent works one task** and must name a concrete detail (product, ingredient,
  claim, price or peer). The prompt lists points already made and asks for new ones.
- **Repeat filter:** an AI post that mostly repeats an earlier one (over 60% word overlap,
  brand and prices ignored) is replaced by that agent's own task voice and counted, so
  the live-evidence gate shows it.
- **Offline engine:** builds a test plan from the pages it read (price, claims,
  ingredients, data and safety, partner route) and writes each post from the agent's
  task, so the text names this site's details instead of swapping a brand name.
- **Report:** a "Due diligence and test plan" panel with intent, claims with evidence
  chips, product facts, the peers table and each task's pass/fail count. Experiments
  start from the tasks that failed most. The copied report includes both.
- **Gate change:** "Actionable" now also needs a test plan of at least 5 tasks.
- **Phone fix:** the two report cards stack under 860 px (an inline two-column style
  overrode the phone rule).
- **Market fix:** switching to website mode replaces a sample idea's market with "People
  who would visit this website".

**Limits.** Shoal runs in the browser, so it cannot search the web: peers come from the
AI model's own knowledge and are labelled unverified. Checking them needs a search API
on a server (for example a small proxy with a search key), which this page does not have.
Pages that block the public readers are skipped. The offline engine cannot name peers.

## Update, 23 Dec 2026: enterprise review fixes

From the Shoal enterprise review (overall 1.8 of 5), the top three fixes:

1. **Signal from what agents say.** The headline signal is now measured from each agent's
   latest post (the stance the post states), not from the opinion model's starting
   dials. The live prompt no longer gives agents a numeric starting attitude. The
   stability gate now needs 3 live AI reruns; the opinion model is shown as a second
   reading only.
2. **Honest data note and confidential mode.** The page now lists every place data goes:
   the chosen AI provider, r.jina.ai and api.allorigins.win (Read site), Google Fonts,
   and browser storage (keys in plain text, brief, ledger, records). Confidential mode
   turns off the page readers and Google Fonts and keeps keys, brief and records in the
   tab.
3. **Signed run record.** Each run's inputs, settings, provider and model, every prompt and
   reply, posts, reruns, gates and decision are hashed (SHA-256, canonical JSON) and signed
   (ECDSA P-256, non-extractable key in IndexedDB), with each record naming the previous
   one. Ledger entries link their record and show when they no longer match it.
