# Origin Lens: AI content detector

> Origin Lens scores text, documents and images from 0 to 100 for how likely they were made by AI, shows how much of the content is flagged, and highlights the exact sentences or image regions behind the score. A World of AI instrument by planetAI LLP.

Page: https://world-of-ai.co.in/origin-lens.html

## Scale
0 to 19 likely human, 20 to 39 mostly human, 40 to 59 uncertain, 60 to 79 AI-assisted, 80 to 100 likely AI.

## How it works
- Text and images are analysed in the browser. Nothing leaves the page unless the user runs an optional check.
- Open model check: free, no key needed. Sends the text to planetAI's detector on Hugging Face, where it is scored and discarded, never stored.
- Claude check: asks Claude to judge the writing, using the user's own Claude usage.
- Images: JPEG, PNG or WebP, with a heatmap of regions whose noise texture looks generated.

A score is a likelihood, not proof of authorship.
