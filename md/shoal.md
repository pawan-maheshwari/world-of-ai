# Shoal: multi-agent startup idea simulator

> Shoal lets you rehearse a startup idea, or test a live website, with a crowd of AI agents: early customers, mainstream buyers, investors, partners, media, regulators and rivals argue over it round by round. Add world events mid-run, watch each group drift, then read the objections and question any agent. A World of AI product by planetAI LLP, in the spirit of MiroFish.

Page: https://world-of-ai.co.in/shoal.html

## Website mode
Shoal reads a page, checks it against Vercel's Web Interface Guidelines, then lets the AI audience react and shows whether visitors would sign up.

## Due diligence and test plan
Before the crowd speaks, a ResearchAgent reads up to three more pages of the site (product, ingredients or about, pricing), works out the offer and audience, lists peers buyers compare it with (from the model's own knowledge, labelled unverified), marks each claim as backed by evidence or not, and designs a test plan of 6-9 tasks tied to audience groups. Each agent works one task and must cite a concrete detail; near-duplicate posts are replaced. The report shows the dossier and each task's pass/fail count.

## Results as a Service
Shoal proposes paying for results, not runs. Each run is checked against five gates Shoal can verify itself: a live AI audience wrote at least 90% of posts, enough readable input, every paying group heard, a stable signal across 3 live AI reruns (within 15 points), and named objections with tests. A run that passes becomes a Decision Brief with a plain-words decision and three predictions to check against reality; a run that misses a gate is a free rehearsal. A results ledger, stored only in the browser, tracks accepted briefs, before-and-after signal for the same idea or site, and a hit rate from the reality checks. Proposed prices: Rehearse free, Decision Brief $99 per accepted brief, Outcome Partner $490 a quarter plus $49 per accepted brief; no payment is taken on the page. Case study: DISHA Career Lab and AIShorts, tested on 7 Dec 2026.

## How the signal is measured
The headline signal comes from what the agents said: each agent's latest post counts once, at the view it states (a live AI gives each post a stance from -1 to 1; template posts count as support or objection). Paying groups are weighted; rivals are shown but not counted. The live AI is no longer told any starting attitude. The opinion model's dials are still shown as a second reading. With a live audience, Shoal checks stability by asking the AI again, three times, for every speaking agent's final view.

## Where your data goes, and confidential mode
With a live audience, the brief, page text and screenshots go to the AI provider you choose. Read site uses two public page readers, r.jina.ai and api.allorigins.win, and Google Fonts serves the page's fonts. API keys, the last brief, the ledger and run records are saved in the browser. Confidential mode turns off the page readers and Google Fonts and keeps keys, the brief and run records in the tab only.

## Signed run records
Every run gets a record of its inputs, settings, AI provider and model, every prompt and reply, every post, the reruns, the five gates and the decision. Shoal hashes it with SHA-256 and signs it with an ECDSA P-256 key the browser makes and cannot export; each record names the previous one. Records can be downloaded and checked on the page.

## Limits
Shoal is a rehearsal, not a forecast. It shows possible reactions and objections; reruns will differ. Without an AI key the audience writes template posts; with a key, a live model plays the audience.
