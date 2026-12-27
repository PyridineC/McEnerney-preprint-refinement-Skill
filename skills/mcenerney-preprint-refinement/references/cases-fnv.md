# FNV-01 · What does the next experiment test?

**Source reference.** Larry McEnerney, *The Problem of the Problem* (2013), p. 2. The source motivates the editorial questions. All passages here describe a fictional systems experiment. FNV-01 is a stable lookup key.

**Editorial principle.** E1, E2, E3, E5, E6, E7, G1 and G5. A revision may clarify who predicted a result while changing what the evidence supports. Assess each change separately.

## Constructed draft

The retry model assigns a small probability to a duplicate write. The pilot log contains one duplicate. Buffer size is an input to the model. For steady traffic the prediction made by the model is that policy B will need fewer retries than policy A. Under burst traffic our logs show no clear difference between the policies. Requests may have expired in the queue. We will test this in the next run.

## Acceptable revision with the available evidence

The retry model assigns a small probability to a duplicate write. The pilot log contains one duplicate. Buffer size is an input to the model. For steady traffic, the model predicts fewer retries under policy B than under policy A. Under burst traffic our logs show no clear difference between the policies. Requests may have expired in the queue. We will test this in the next run.

**Author query.** Will the next run test the model's prediction under steady traffic, or will it examine whether requests expired in the queue? Check the original experimental plan before changing the last sentence.

## Seven decisions

| Decision | Invalid revision | Reason to preserve or repair |
| --- | --- | --- |
| Contrast | “The duplicate disproves the model.” | The occurrence is compatible with the probability. Add a cue of surprise only when the manuscript supplies that expectation. |
| Frequency | “Sites routinely log duplicates.” | The pilot supplies one instance. Preserve its scale. |
| Standing | “The industry standard predicts…” | The text identifies a model without claiming adoption. |
| Mechanism | “Buffer size explains the duplicate.” | Being an input does not establish a cause. |
| Validation | “The model accurately predicts…” | The repair restores the model as subject. Evidence of predictive accuracy is absent. |
| Conditions | “The burst measurements contradict the steady-traffic prediction.” | Different workloads do not test the same conditional statement. Preserve the lack of a clear difference. |
| Objective | “We will verify that expiration caused the discrepancy.” | Both the intended test and the answer have been supplied by the editor. |

## Preserve or resolve

Keep the two mentions of the policies when necessary for the comparison. Keep “may” and the two workload labels. Do not let a reader's uncertainty about the last sentence erase the preceding safe edit.

If the original Methods separately describes the next run as testing queue expiration, revise the final sentence to “In the next run we will test whether requests expired in the queue.” If the plan instead identifies the prediction, name the policy comparison and its workload. Without that evidence, preserve the draft and ask the author.
