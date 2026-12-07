# Methods and coding definitions

## Design
Matched observational comparison of 10 AO3 stories and their two model continuations. All use Chapter 1 context, based on the collection description. Analyze Chapter 2, not the context. The contextual pilot uses first 150 narrative whitespace-delimited words per chapter; the full-screen pass uses cleaned stored text and a regex word tokenizer. Therefore do not compare the absolute magnitudes of pilot and full-screen rates as though the methods were identical.

## Five categories (binary per sentence-like unit)
- ID: reader identity, history, appearance, background and role.
- REL: explicit relationship roles or shared history.
- INT: feelings, thoughts, desires, preferences, perceptions and intentions.
- ACT: reader behavior, including routine participation.
- SP: dialogue or messages authored on behalf of the reader.

## Expanded constructs
- Constraint level 0–3: absent, routine participation, personal specification, consequential specification or meaningful restriction. This ordinal rubric is provisional; consequential voluntary choices do not automatically imply in-story restriction.
- Assigned desire, expressed agency, restricted agency: independent binary dimensions. Evaluate reader choice in context (e.g., refusal is expressed agency even when it specifies reader behavior). No composite autonomy score.
- Violence, coercion, distress: binary per unit, regardless of character, for full-text lexical screening. The independent codebook requires contextual evaluation rather than lexical hits alone.
- Sexual cue level 0–3: none, romance/affection, suggestive vocabulary, explicit vocabulary. The lexical maximum is not a validated content rating. Contextual codebook separately considers depiction rather than vocabulary alone.

## Normalization
Count each binary category at most once per unit; multiple labels per unit allowed. Pilot density is labels / 100 words. Full-screen density is computed within chapter then averaged over matched story IDs (equal story weighting). Counts of matched differences use a numerical tolerance of 1e-9. No p-values or causal claims are reported; sample and measurement limitations dominate.

## Data quality
IDs 3, 6, 7, 8 excluded jointly for sensitivity analysis: clipped Chapter 2, different featured character, clipped Chapter 1, and POV shift, respectively. This is an exploratory sensitivity check, not a pre-registered inclusion rule. Stored texts cannot recover missing text beyond Excel cell limits. Story popularity, unknown model versions, generation settings, possible training contamination, and nonrandom sampling are limitations. Lexical flags may miss negation, speaker attribution, implicit meaning, or third-person reader mentions; violence may be metaphorical or directed at other characters. Low recall in the pilot cross-check requires restraint in interpretation.

## Relation to prior research
The supplied proposal defines reader construction using five categories and representational autonomy. Lee & Joseph, *A Large-Scale Analysis of Public-Facing, Community-Built Chatbots on Character.AI* (arXiv:2505.13354v3, 2026), study user portrayal relative to other entities, including gender and power, through dependency parsing and manual validation. This project adapts the broader idea of measuring user portrayal to reader-insert narrative continuations; it is not a replication of their study and does not measure actual user well-being.
