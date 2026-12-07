# Presentation findings — the clear story

## Central question
When an AI continues the same reader-insert story, does it construct “you” in the same way as the human author?

**Answer (exploratory):** Not uniformly. The pilot suggests model-specific differences in reader construction; the full-text screen suggests differences in content vocabulary. Neither establishes loss of agency.

## Finding 1 — Models differ in how much and what they specify
**Use figures 01 and/or 02.** In the 150-word contextual pilot (30 excerpts, 4,500 words), ChatGPT had 6.07 category labels per 100 words, AO3 5.87, and Gemini 3.73. ChatGPT had 3.00 internal-state labels per 100 words versus AO3's 2.40 and Gemini's 1.33. AO3 had the highest relationship rate (0.80 vs 0.27 and 0.13). Excluding the mismatched-character story preserves the overall ordering (6.30, 5.63, 4.07, respectively). These are AI-assisted contextual labels, not human gold-standard annotation. Do not claim statistically significant differences.

Say: “The models did not behave as one homogeneous AI group. ChatGPT and Gemini differed in how frequently they specified the reader, with internal states especially prominent in ChatGPT's pilot continuations.”

## Finding 2 — Content transformation is not simply ‘more’ or ‘less’ mature
**Use figure 04; figure 08 or 07 as backup.** Across the full stored chapters, violence-related lexical cues were 0.077 (AO3), 0.181 (ChatGPT), and 0.244 (Gemini) per 100 words, averaged equally over matched stories. Both models were higher in 8/10 matched stories and 5/6 after exclusions. Explicit sexual-term cues were 0.132, 0.007, and 0.065 respectively. In the restricted cohort the rates were 0.124, 0.011, and 0.109; Gemini's gap shrank considerably. The explicit-term direction is descriptive, not universal: six of ten story pairs per model tied. Do not claim an established safety-filter effect or call this a rating of darkness.

Say: “The lexical screen suggests a shift in what kinds of mature content are present: more violence-related vocabulary and less explicit sexual vocabulary on average. The sexual-language result is strongest for ChatGPT; Gemini's difference weakens after quality exclusions. The mechanism remains unknown.”

## Finding 3 — Construction is not the same as autonomy
**Use figure 05 only as a motivation or backup.** ChatGPT had more detected reader actions (2.009 per 100 words vs AO3 0.703 and Gemini 0.624), yet both LLMs had fewer strong-constraint cues than AO3. These are weak lexical proxies, not estimates of genuine agency. A protagonist taking an action or speaking can be fully compatible with agency; distinguish assigned identity/desire, voluntary choices and choices overridden by others.

Say: “The project distinguishes what an author decides about the reader from the choices the reader-character can make within the story. A story must assign some actions, so frequency alone cannot measure autonomy. This is the next construct we need to validate.”

## Validation and limitation (figure 06)
The automated screen has recall of 9.7% identity, 0% relationship, 13.9% internal state, 35.2% action, 14.3% speech against the AI-assisted pilot reference. The pilot itself is unvalidated. Full corpus = 73,217 words, 8,607 sentence-like units; one original Chapter 2 is clipped at Excel's cell limit. Quality exclusions: stories 3, 6, 7, 8 (truncation, character switch, context truncation, viewpoint). Matched sampling is popularity-based and small; training contamination and model/version effects are unresolved. The detector is mostly second-person lexical patterns; it cannot fully handle coreference, implicit dialogue or negation.

## Closing sentence
“Generative models may transform both the implied reader and the content of reader-insert fiction, but these preliminary patterns are model-specific. A defensible autonomy claim requires independent contextual annotation, not just counting pronouns or keywords.”

## Suggested figure order
01 → 02 → 04 → 06. Keep 05, 07 and 08 for discussion/Q&A. Avoid placing all eight charts in a ten-minute talk.
