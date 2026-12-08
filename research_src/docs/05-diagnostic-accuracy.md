# Module 5: Diagnostic accuracy

A special test is only as useful as its ability to change what you believe about your patient. This module covers the 2×2 table and every statistic built from it, from sensitivity and specificity to likelihood ratios and post-test probability, and how to judge whether a diagnostic study's numbers can be trusted.

!!! info "Related activities"
    Practice the calculations in the [Clinical Statistics Review](https://docdochoggarth.github.io/Clinical_Stats/clinical-statistics-review.html), then test yourself in the [Diagnose Before Discharge escape room](https://docdochoggarth.github.io/Clinical_Stats/Clinical_Stats_Escape_Room.html).

## The worked example used on this page

A new special test for ACL tears is studied in 200 patients with acute knee injuries. Every patient also has an MRI, the reference standard. 60 of the 200 have a tear (prevalence 30%).

|  | Tear on MRI | No tear on MRI | Total |
| --- | --- | --- | --- |
| **Test positive** | 51 (TP) | 7 (FP) | 58 |
| **Test negative** | 9 (FN) | 133 (TN) | 142 |
| **Total** | 60 | 140 | 200 |

Every number on this page comes from this table.

## Building the table

### 2×2 table {#two-by-two-table}
A table that cross-classifies patients by their test result (positive or negative) and their true condition according to a reference standard (present or absent).

<span class="pt-example">PT example:</span> The ACL table above.

!!! tip "Exam tip"
    Always set it up the same way: condition present on the **left** column, test positive on the **top** row. Then sensitivity and specificity are both read down the columns, and predictive values across the rows.

### Reference standard {#reference-standard}
The best available method for deciding whether a patient truly has the condition, against which a new test is judged; often called the gold standard.

<span class="pt-example">PT example:</span> MRI or arthroscopy for an ACL tear; nerve conduction studies for carpal tunnel syndrome.

!!! tip "Exam tip"
    A test can never look more accurate than the reference standard it is compared with. See also [gold standard](06-validity-and-reliability.md#gold-standard).

### True positive {#true-positive}
A patient who has the condition and tests positive (cell TP).

<span class="pt-example">PT example:</span> 51 patients with an ACL tear had a positive test.

!!! tip "Exam tip"
    True positives sit at top-left of a correctly built 2×2 table.

### False positive {#false-positive}
A patient who does not have the condition but tests positive (cell FP).

<span class="pt-example">PT example:</span> 7 patients with an intact ACL had a positive test.

!!! tip "Exam tip"
    False positives lead to unnecessary imaging, referral, or treatment. Highly [specific](#specificity) tests produce few of them.

### False negative {#false-negative}
A patient who has the condition but tests negative (cell FN).

<span class="pt-example">PT example:</span> 9 patients with a torn ACL had a negative test.

!!! tip "Exam tip"
    False negatives mean missed diagnoses, the bigger worry when screening for serious pathology. Highly [sensitive](#sensitivity) tests produce few of them.

### True negative {#true-negative}
A patient who does not have the condition and tests negative (cell TN).

<span class="pt-example">PT example:</span> 133 patients with an intact ACL had a negative test.

!!! tip "Exam tip"
    True negatives sit at bottom-right of the table.

## Properties of the test

### Sensitivity {#sensitivity}
The proportion of people who **have** the condition whom the test correctly identifies as positive; the true positive rate.

\[
\text{Sensitivity} = \frac{TP}{TP + FN} = \frac{51}{60} = 0.85
\]

<span class="pt-example">PT example:</span> The test catches 85% of ACL tears.

!!! tip "Exam tip"
    Sensitivity is calculated only from people **with** the condition (the left column). It does not depend on prevalence.

### Specificity {#specificity}
The proportion of people who **do not** have the condition whom the test correctly identifies as negative; the true negative rate.

\[
\text{Specificity} = \frac{TN}{TN + FP} = \frac{133}{140} = 0.95
\]

<span class="pt-example">PT example:</span> 95% of patients with an intact ACL test negative.

!!! tip "Exam tip"
    Specificity is calculated only from people **without** the condition (the right column). It also does not depend on prevalence.

### SnNout {#snnout}
A memory aid: when a test has high **S**e**n**sitivity, a **N**egative result helps rule the condition **out**.

<span class="pt-example">PT example:</span> A highly sensitive screening question for cauda equina syndrome. If the patient answers "no," the condition becomes much less likely.

!!! tip "Exam tip"
    Use highly sensitive tests early, for screening and exclusion. SnNout is a rule of thumb: the negative [likelihood ratio](#negative-likelihood-ratio) tells you how strongly a negative result rules out.

### SpPin {#sppin}
A memory aid: when a test has high **Sp**ecificity, a **P**ositive result helps rule the condition **in**.

<span class="pt-example">PT example:</span> With 95% specificity, a positive result on the ACL test makes a tear much more likely.

!!! tip "Exam tip"
    Use highly specific tests to confirm a suspected diagnosis. As with SnNout, the [positive likelihood ratio](#positive-likelihood-ratio) gives the precise strength.

### Screening and confirmatory tests {#screening-confirmatory-tests}
Tests used to find or exclude a condition need high sensitivity, while tests used to confirm a condition need high specificity.

<span class="pt-example">PT example:</span> In a patient with neck pain, clear a cervical myelopathy first with a sensitive cluster of screening tests, then use specific tests if the screen is positive.

!!! tip "Exam tip"
    Order matters clinically: screen (sensitive) first, then confirm (specific).

## Properties of the result

### Pretest probability {#pretest-probability}
The probability that a patient has the condition before the test is done, estimated from prevalence in similar patients and from the history and other findings.

<span class="pt-example">PT example:</span> In this study's population of acute knee injuries, the pretest probability of an ACL tear is 60/200 = 30%.

!!! tip "Exam tip"
    The same test result means different things at different pretest probabilities. Always start by estimating it.

### Positive predictive value {#positive-predictive-value}
The proportion of people with a **positive test** who actually have the condition.

\[
\text{PPV} = \frac{TP}{TP + FP} = \frac{51}{58} = 0.88
\]

<span class="pt-example">PT example:</span> A patient from this population who tests positive has an 88% chance of having an ACL tear.

!!! tip "Exam tip"
    PPV reads **across the top row**, starting from the test result. It falls as prevalence falls (see [below](#prevalence-and-predictive-values)).

### Negative predictive value {#negative-predictive-value}
The proportion of people with a **negative test** who truly do not have the condition.

\[
\text{NPV} = \frac{TN}{TN + FN} = \frac{133}{142} = 0.94
\]

<span class="pt-example">PT example:</span> A patient from this population who tests negative has a 94% chance of having an intact ACL.

!!! tip "Exam tip"
    NPV reads **across the bottom row**, and it rises as prevalence falls.

### How prevalence changes predictive values {#prevalence-and-predictive-values}
Predictive values change with prevalence even when sensitivity and specificity stay the same, because prevalence changes the mix of true and false results.

<span class="pt-example">PT example:</span> Use the same test (sensitivity 0.85, specificity 0.95) to screen 2,000 high-school athletes with mild knee complaints, where only 5% have a tear. There are 85 true positives and 95 false positives, so PPV drops from 88% to 47%, while NPV rises to over 99%.

!!! tip "Exam tip"
    In low-prevalence settings, even a good test produces many false positives. That's why predictive values from one study don't transfer to a different clinic, while likelihood ratios do.

### Positive likelihood ratio {#positive-likelihood-ratio}
How many times more likely a positive result is in someone with the condition than in someone without it.

\[
LR^{+} = \frac{\text{sensitivity}}{1 - \text{specificity}} = \frac{0.85}{0.05} = 17
\]

<span class="pt-example">PT example:</span> A positive result is 17 times more likely in a knee with a torn ACL than in an intact one.

!!! tip "Exam tip"
    Common benchmarks for LR+: above 10 = large, often conclusive shift; 5–10 = moderate; 2–5 = small; 1–2 = rarely important. An LR of 1 means the test changes nothing.

### Negative likelihood ratio {#negative-likelihood-ratio}
How likely a negative result is in someone with the condition compared with someone without it.

\[
LR^{-} = \frac{1 - \text{sensitivity}}{\text{specificity}} = \frac{0.15}{0.95} = 0.16
\]

<span class="pt-example">PT example:</span> A negative result is about one-sixth as likely in a torn ACL as in an intact one, so it moderately lowers the probability of a tear.

!!! tip "Exam tip"
    For LR−, smaller is better: below 0.1 = large shift; 0.1–0.2 = moderate; 0.2–0.5 = small; 0.5–1 = rarely important.

### Odds and probability {#odds-and-probability}
Probability is the chance an event happens out of all possibilities; odds compare the chance it happens with the chance it does not.

\[
\text{odds} = \frac{p}{1 - p} \qquad p = \frac{\text{odds}}{1 + \text{odds}}
\]

<span class="pt-example">PT example:</span> A 30% pretest probability equals odds of 0.30 / 0.70 = 0.43.

!!! tip "Exam tip"
    Likelihood ratios multiply odds, not probabilities. Convert to odds, multiply, then convert back.

### Post-test probability {#post-test-probability}
The probability that the patient has the condition after the test result is known.

\[
\text{post-test odds} = \text{pretest odds} \times LR
\]

<span class="pt-example">PT example:</span> Pretest odds 0.43 × LR+ 17 = post-test odds 7.3, which is a post-test probability of 88%. After a negative test: 0.43 × 0.16 = 0.068, which is a probability of 6%. The positive result moved the patient from 30% to 88%. The negative result moved them from 30% to 6%.

!!! tip "Exam tip"
    The question to ask of any test: does the post-test probability cross my threshold to treat, refer, or stop testing?

### Fagan nomogram {#fagan-nomogram}
A chart with three vertical scales (pretest probability, likelihood ratio, post-test probability) that gives the post-test probability by drawing a straight line, with no arithmetic.

<span class="pt-example">PT example:</span> A ruler laid from 30% on the left scale through 17 on the middle scale crosses the right scale at about 88%.

!!! tip "Exam tip"
    The nomogram and the odds calculation give the same answer. Use whichever is quicker.

### Receiver operating characteristic (ROC) curve {#roc-curve}
A graph that plots sensitivity against 1 − specificity for every possible cut-off score of a test, used to choose the best cut-off and to summarize overall accuracy.

<span class="pt-example">PT example:</span> An ROC curve for the Timed Up and Go shows that a cut-off of 13.5 seconds best separates fallers from non-fallers in community-dwelling older adults.

!!! tip "Exam tip"
    The **area under the curve** (AUC) runs from 0.5 (no better than a coin flip) to 1.0 (perfect). The point closest to the top-left corner is usually the best cut-off.

### Test cluster {#test-cluster}
A set of tests or findings interpreted together, often requiring a minimum number to be positive, to improve diagnostic accuracy over any single test.

<span class="pt-example">PT example:</span> Requiring 3 of 5 sacroiliac provocation tests to be positive raises specificity compared with relying on any one test.

!!! tip "Exam tip"
    Requiring more tests to be positive increases specificity (and LR+) but lowers sensitivity.

## Appraising a diagnostic accuracy study

### Spectrum bias {#spectrum-bias}
Distorted accuracy estimates that occur when a study's patients don't reflect the range of severity and similar-looking conditions seen in real practice.

<span class="pt-example">PT example:</span> A study compares patients with obvious, complete ACL ruptures against healthy athletes with no knee complaints. The test looks far more accurate than it would in a clinic, where it must separate partial tears from other painful knees.

!!! tip "Exam tip"
    Ask: were the study's patients like the ones I'd use this test on? Studies that compare severe cases with healthy controls inflate both sensitivity and specificity.

### Verification bias {#verification-bias}
Bias that occurs when not every patient in a study receives the reference standard, usually because only those with a positive test are sent for it; also called work-up bias.

<span class="pt-example">PT example:</span> Only patients with a positive special test are referred for MRI, so tears in patients who tested negative are never found.

!!! tip "Exam tip"
    When mostly test-positive patients get verified, sensitivity is usually overestimated and specificity underestimated. In a good study, **every** patient gets the same reference standard.

### QUADAS-2 {#quadas-2}
A tool for appraising diagnostic accuracy studies that rates risk of bias in four areas: patient selection, the index test, the reference standard, and flow and timing.

<span class="pt-example">PT example:</span> A systematic review of shoulder impingement tests uses QUADAS-2 and finds that most studies had high risk of bias in patient selection.

!!! tip "Exam tip"
    QUADAS-2 is to diagnostic studies what the [PEDro scale](10-evidence-based-practice.md#pedro-scale) is to intervention trials. It also asks whether each study applies to your question.
