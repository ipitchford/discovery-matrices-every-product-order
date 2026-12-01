# Review summary (internal, AI-assisted)

This is a public summary of the internal checking of version 0.1.0-candidate, without scores. It is not peer review,
independent reproduction or formal verification. No human referee has assessed the paper.

## What was done (25 November - 1 December 2026)

1. **A combined Claude review panel in five roles** (editor, methodology, domain and literature, perspective,
   devil's advocate). The proofs were checked line by line and independently recomputed: a from-scratch subset
   closure against both implementations, random separated-block tests of the crossing theorem with zeros at the
   boundary, and two-valued tests of the earlier release's chord inequality. No correctness error was found. The
   decisive objection was editorial: the earlier Evidence Press release, which had already settled n = 2, was not
   cited, and the case n = 2 was presented as new.
2. **An independent proof audit** of the original proofs, which asked for the interlacing step to be justified (now by
   Rolle's theorem) and for the positive-input extension to be proved in full rather than sketched.
3. **One revision round with extensions.** The paper was recast as a follow-up that cites the earlier release
   throughout and recovers n = 2; Section 6 states that the chord inequality remains open while the implication it
   was meant to give is proved; the positive-input case became Lemma 3.3(ii) and Theorem 3.4, strengthened to the
   condition U_n(S) > 0; the title and abstract were narrowed so that "every fixed order" does not cover arbitrary
   mixtures; a context-first introduction was written. Extensions: Theorem 5.1 (every adjacent-order mixture) and
   Proposition 5.2 (an exact counterexample for (9U_1 + U_4)/10). The validators used `assert`, which does nothing
   under `python -O`; every check is now explicit, and negative controls were added.
4. **A re-review and two further proof audits** of the new and rewritten proofs. The re-review found claims that
   were not backed by the code (a "wrong SMAWK caught" claim; a false statement about three or more orders) and minor
   notation and pinpoint issues; all were fixed, and the mutant-SMAWK test and the failing three-order variants were
   added to `extensions.py`. The audits raised only minor wording and accounting items, all applied.
5. **Claim-to-output binding**: every number in the text was matched to a program output or a cited source.
6. **Clean replays** by the lead and by the publisher.

## Objections and how they were handled

| Objection | Disposition |
|---|---|
| The earlier release is uncited and n = 2 is claimed as new | Recast as a follow-up; n = 2 stated as recovered by a different proof |
| Status of the earlier chord conjecture unclear | Section 6: the conjecture is open; its intended consequence is proved; an exact example shows single crossing alone does not give it |
| Positive-input extension only sketched | Full proofs (Lemma 3.3(ii), Theorem 3.4) |
| "Every fixed order" overclaims for mixtures | Title and abstract narrowed; Section 5 states which mixtures work and gives a counterexample |
| Validators pass under `python -O` | Explicit checks; leftmost-tie SMAWK mutant and chord control as negative controls |
| Novelty search out of date | Redone 25 November 2026; Vovk (arXiv:2611.28708) added; Dubey-Huo read in full |

The attempted proof of the chord inequality did not succeed and is not claimed. Mixtures with a degree gap of two have
evidence only. No second-model (Astra/Codex) adversarial review ran for this release.
