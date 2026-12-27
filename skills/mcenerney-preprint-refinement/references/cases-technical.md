# Technical boundary cases

All TEC entries are **Constructed Examples** for transfer to technical English. None is a handout quotation or scientific claim about a real system. The stated local context is the entire evidence for each decision.

## TEC-01 · Prediction and observation · E1, G1

Source. “A decrease is predicted by model M. In the measurements no decrease was detected by us.”

Possible edit. “Model M predicts a decrease. We detected no decrease in the measurements.” Preserve the observational limit. “The measurements disproved M” would require a new inference.

## TEC-02 · Different statistics · E2, E5

Source. “The median delay for A was 4 ms. For B, 6 ms was the 95th percentile of delay.”

Possible edit. “The median delay for A was 4 ms. The 95th percentile of delay for B was 6 ms.” Retain separate statistic labels. A ranking of the medians is unavailable.

## TEC-03 · Unequal baselines · E2, G1

Source. “A cut energy use by 12% relative to idle mode. B cut energy use by 15% relative to full load.”

Keep both baselines. “B saved more energy” cannot be inferred. Do not recompute a common denominator.

## TEC-04 · Occurrence and probability · E3, G5

Source. “The model assigns a low probability to a timeout. One occurred.”

Keep. The occurrence alone establishes neither a contradiction nor the author's surprise. Use FNV-01 to distinguish marking an existing expectation from adding one.

## TEC-05 · Necessary condition · E4, E5

Source. “To reconstruct the order, we need a shared clock.”

Keep. “A shared clock lets us reconstruct the order” would assert sufficiency. Do not infer that synchronization is the only obstacle, or that reconstruction succeeded.

## TEC-06 · Partial result · E5, E8

Source. “We prove an upper bound. The exact maximum remains unknown.”

Keep. “We determine the maximum” overstates the result. Merely saying “We study the maximum” loses the bound.

## TEC-07 · Two domains · E5, E2

Source. “The bound holds for arbitrary graphs. We examined its tightness numerically only on triangular meshes.”

Keep the general domain of the bound and the restricted numerical check. A shared introductory phrase “On triangular meshes” would obscure the reach of the proof. Removing “only” can hide the experimental limit.

## TEC-08 · Quantifiers, negation and focus · E5

“For every input there is a schedule” permits different schedules. “One schedule works for every input” is stronger. “Not all runs converged” allows some to have converged. “No runs converged” rules that out. “We measured only latency” restricts the metric. “Only we measured latency” restricts the actor. Keep all three distinctions.

## TEC-09 · Which diameter? · E6, E5

Source. “We extracted a tree T from the graph G. We then measured its diameter.”

With no further evidence, preserve and ask whether the measured object is T or G. If the original protocol explicitly identifies T as the sole object of this measurement, “We then measured the diameter of T” is supported. Proximity alone does not settle it.

## TEC-10 · Which process? · E6, E1

Source. “The sender notified the receiver after it restarted.”

Both processes can restart. Leave the pronoun and ask which process restarted. Do not resolve agency from a conventional protocol. Correct an independent typo elsewhere if requested.

## TEC-11 · Dynamic reference · E6, G1

Source. “A proof of the bound is given in Appendix~\ref{app:proof}.”

Keep the reference and key. If the link is clear and the passive maintains the topic, leave the sentence. Never replace the command with a guessed appendix letter or quietly retarget a broken label.

## TEC-12 · Conditional follow-up · E7, G5

Source. “Can the schedule be recovered? If so, is it unique?”

Keep both questions. “Why is the recovered schedule unique?” presupposes recovery and uniqueness. An announced future analysis is no answer yet.

## TEC-13 · A repeated name · E8, E6

Source. “The queue stores the reference count beside the retry count. Only the reference count is reset.”

Keep the noun. “Only the count is reset” loses identity. A synonym suggesting a third counter is equally costly.

## TEC-14 · TeX and evidential scope · E1, E5, E8

Source. `For $n > 1$, the bound in Eq.~\eqref{eq:main} hold under the assumptions of \cite{smith}.`

Accept. `For $n > 1$, the bound in Eq.~\eqref{eq:main} holds under the assumptions of \cite{smith}.`

The only defect is agreement. Preserve the hypothesis, citation attachment, nonbreaking space and reference syntax. No fresh explanation of the bound is needed.
