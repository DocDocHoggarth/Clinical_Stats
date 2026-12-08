# Module 8: Inferential statistics and hypothesis testing

Inferential statistics decide whether a result in a sample is strong enough to believe about the population. This module covers probability, hypothesis testing, the two types of error, power and effect size, and the tests used to compare group means.

!!! info "Related activity"
    Work through hypotheses, p-values and sample size with one study in [Interpreting PT Research](https://docdochoggarth.github.io/Clinical_Stats/IntroToStats.html).

## Foundations

### Inferential statistics {#inferential-statistics}
Statistical methods that use sample data to draw conclusions about a population, estimate parameters, test hypotheses, and make predictions.

<span class="pt-example">PT example:</span> Concluding from 120 trial participants that a balance program reduces falls in community-dwelling older adults in general.

!!! tip "Exam tip"
    Inference always carries a known risk of being wrong. That's what α, p-values and confidence intervals quantify.

### Probability {#probability}
The chance that an event will occur, from 0 (impossible) to 1 (certain), classically the number of favorable outcomes divided by all possible outcomes.

<span class="pt-example">PT example:</span> If 12 of 100 patients with a hip fracture fall again within a year, the estimated probability of a repeat fall is 0.12.

!!! tip "Exam tip"
    Probability can be written as a fraction, decimal, or percentage: 1/4 = 0.25 = 25%.

## Hypotheses

### Research hypothesis {#research-hypothesis}
The researcher's prediction, stated before the study, about the relationship or difference expected between variables.

<span class="pt-example">PT example:</span> "Adding hip strengthening to knee exercise will reduce pain more than knee exercise alone in patellofemoral pain."

!!! tip "Exam tip"
    A good hypothesis is testable and names the variables and the expected direction.

### Null hypothesis (H₀) {#null-hypothesis}
The statistical hypothesis that there is no difference or no relationship in the population; any difference in the sample is due to chance.

<span class="pt-example">PT example:</span> H₀: mean pain reduction is the same with and without hip strengthening (μ₁ = μ₂).

!!! tip "Exam tip"
    The test is always of the null. You either **reject** H₀ or **fail to reject** it. You never "accept" or "prove" it.

### Alternative hypothesis (H₁) {#alternative-hypothesis}
The statistical hypothesis that a difference or relationship does exist in the population; also written Hₐ.

<span class="pt-example">PT example:</span> H₁: mean pain reduction differs between the groups (μ₁ ≠ μ₂).

!!! tip "Exam tip"
    The alternative is what the researcher usually hopes to support. Its wording (≠, >, or <) decides whether the test is [two-tailed or one-tailed](#two-tailed-test).

### Hypothesis testing {#hypothesis-testing}
A decision process for judging whether sample data give enough evidence to reject the null hypothesis.

1. State H₀ and H₁.
2. Choose the significance level (α), usually 0.05.
3. Choose the appropriate statistical test.
4. Collect data and calculate the test statistic and p-value.
5. Reject H₀ if p ≤ α (or if the test statistic falls in the critical region); otherwise fail to reject H₀.
6. Interpret the result in clinical terms, including effect size and confidence interval.

<span class="pt-example">PT example:</span> The hip-strengthening trial sets α = 0.05, runs an independent t-test, gets p = 0.02, and rejects H₀.

!!! tip "Exam tip"
    The jury-trial analogy: H₀ is "innocent." The data must show guilt beyond reasonable doubt (p ≤ α) to convict (reject H₀). An acquittal doesn't prove innocence.

### Test statistic {#test-statistic}
A number calculated from sample data (such as t, F, z, or χ²) that measures how far the result is from what the null hypothesis predicts, relative to the variability in the data.

<span class="pt-example">PT example:</span> The trial's independent t-test gives t(58) = 2.4.

!!! tip "Exam tip"
    Most test statistics are signal ÷ noise. A bigger difference or less variability gives a bigger statistic and a smaller p.

## Making the decision

### Significance level (α) {#alpha}
The probability of rejecting the null hypothesis when it is actually true (a Type I error) that the researcher agrees to accept, set before the study.

<span class="pt-example">PT example:</span> With α = 0.05, the researcher accepts a 5% risk of concluding hip strengthening works when it doesn't.

!!! tip "Exam tip"
    Common α levels are 0.05, 0.01 and 0.10. Lowering α reduces Type I error but raises the risk of [Type II error](#type-ii-error).

### Critical value {#critical-value}
The cut-off value of the test statistic that separates results leading to rejection of H₀ from those that do not, set by α, the number of tails, and degrees of freedom.

<span class="pt-example">PT example:</span> For a two-tailed z-test at α = 0.05, the critical values are ±1.96.

!!! tip "Exam tip"
    If the test statistic is more extreme than the critical value, reject H₀. This gives the same decision as p ≤ α.

### Critical region {#critical-region}
The range of test-statistic values beyond the critical value, in one or both tails, that leads to rejecting the null hypothesis; also called the rejection region.

<span class="pt-example">PT example:</span> With a two-tailed α = 0.05, the critical region is z below −1.96 or above +1.96, which is 2.5% in each tail.

!!! tip "Exam tip"
    The noncritical region is everything between the critical values, where you fail to reject H₀.

### Two-tailed test {#two-tailed-test}
A test in which the alternative hypothesis allows a difference in either direction, so α is split between both tails of the distribution.

<span class="pt-example">PT example:</span> H₁: the new brace changes knee laxity, either increasing or decreasing it.

!!! tip "Exam tip"
    Two-tailed is the default and the more conservative choice.

### One-tailed test {#one-tailed-test}
A test in which the alternative hypothesis specifies one direction, so all of α sits in one tail.

<span class="pt-example">PT example:</span> H₁: the brace **reduces** laxity. A large increase would not count as significant.

!!! tip "Exam tip"
    A one-tailed test reaches significance more easily in the predicted direction. It must be justified before seeing the data, not chosen afterward.

### p-value {#p-value}
The probability of getting a result at least as extreme as the one observed if the null hypothesis were true.

<span class="pt-example">PT example:</span> p = 0.02 means that if hip strengthening truly made no difference, a difference this large or larger would show up in only 2% of similar studies.

!!! tip "Exam tip"
    p is **not** the probability that H₀ is true, and **not** the chance a Type I error was made. It does not measure how big or important an effect is. Reject H₀ when p ≤ α.

### Statistical vs clinical significance {#clinical-significance}
Statistical significance means a result is unlikely to be due to chance; clinical significance means the effect is large enough to matter to patients.

<span class="pt-example">PT example:</span> In a trial of 2,000 patients, a 0.5-point pain difference reaches p < 0.001, but it falls far short of a 2-point [MCID](06-validity-and-reliability.md#mcid).

!!! tip "Exam tip"
    Large samples can make trivial effects significant. Small samples can miss important ones. Always check the [effect size](#effect-size) and confidence interval against the MCID.

## Errors and power

| | H₀ is actually true | H₀ is actually false |
| --- | --- | --- |
| **Reject H₀** | Type I error (α), a false positive | Correct decision (power, 1 − β) |
| **Fail to reject H₀** | Correct decision (1 − α) | Type II error (β), a false negative |

### Type I error {#type-i-error}
Rejecting the null hypothesis when it is actually true: concluding there is an effect when there isn't one.

<span class="pt-example">PT example:</span> Concluding that a new taping technique improves jump height when it truly has no effect.

!!! tip "Exam tip"
    Type I = a false positive. Its probability is α. Running many tests on the same data raises the overall chance of one.

### Type II error {#type-ii-error}
Failing to reject the null hypothesis when it is actually false: missing a real effect.

<span class="pt-example">PT example:</span> A trial of 20 patients finds no significant benefit from an exercise program that truly does reduce pain.

!!! tip "Exam tip"
    Type II = a false negative. Its probability is β. The most common cause is a sample that is too small.

### Statistical power {#power}
The probability that a test will correctly reject a false null hypothesis, that is, detect an effect that truly exists; equal to 1 − β.

<span class="pt-example">PT example:</span> A trial with 80% power has an 80% chance of detecting the expected difference if it is real.

!!! tip "Exam tip"
    80% power is the usual target. Power rises with larger samples, larger effect sizes, less variability, and a larger α.

### Power analysis {#power-analysis}
A calculation done before a study to find the sample size needed to detect a specified effect size with a chosen α and power.

<span class="pt-example">PT example:</span> To detect a 50 m difference in 6-minute walk distance (SD 80 m) with α = 0.05 and 80% power, about 41 participants are needed per group.

!!! tip "Exam tip"
    A study that reports no difference without a power analysis may simply have been too small to find one.

### Effect size {#effect-size}
A standardized measure of how large a difference or relationship is, independent of sample size.

\[
d = \frac{\bar{x}_1 - \bar{x}_2}{SD_{\text{pooled}}}
\]

<span class="pt-example">PT example:</span> Groups walking 520 m and 475 m with a pooled SD of 60 m have Cohen's *d* = 45 / 60 = 0.75.

!!! tip "Exam tip"
    Cohen's benchmarks: 0.2 = small, 0.5 = medium, 0.8 = large. The p-value tells you whether an effect is likely real; effect size tells you how big it is.

### Standardized mean difference (SMD) {#standardized-mean-difference}
The difference between two groups' means divided by a standard deviation, which puts results measured on different scales into the same units (standard deviations).

<span class="pt-example">PT example:</span> One trial measures pain on a 0–10 numeric scale and another on a 0–100 mm visual analog scale. Converting each to an SMD lets a meta-analysis combine them.

!!! tip "Exam tip"
    Cohen's *d* and Hedges' *g* (*d* with a small-sample correction) are both SMDs, read with the same 0.2 / 0.5 / 0.8 benchmarks. Forest plots in meta-analyses often show SMDs.

### Within-group difference {#within-group-difference}
The change in one group from one time point to another, such as from baseline to follow-up.

<span class="pt-example">PT example:</span> The exercise group's pain dropped from 6.2 to 3.4 points over 8 weeks: a within-group improvement of 2.8 points.

!!! tip "Exam tip"
    A within-group change includes everything that happened over time: the treatment, natural recovery, placebo, and [regression to the mean](06-validity-and-reliability.md#regression-to-the-mean). It does not show that the treatment worked.

### Between-group difference {#between-group-difference}
The difference between groups in their outcome or their change, usually at follow-up; in a randomized trial it estimates the treatment effect.

<span class="pt-example">PT example:</span> The exercise group improved by 2.8 points and the control group by 1.9 points, so the between-group difference is 0.9 points. That falls short of a 2-point [MCID](06-validity-and-reliability.md#mcid), even though both groups improved a lot.

!!! tip "Exam tip"
    Judge a trial by the **between-group** difference and its confidence interval. Abstracts that stress large within-group changes can make a treatment look better than it is.

### Familywise error {#familywise-error}
The increased chance of at least one Type I error when many statistical tests are run at the same α.

<span class="pt-example">PT example:</span> Running ten separate t-tests at α = 0.05 gives about a 40% chance of at least one false positive.

!!! tip "Exam tip"
    This is why researchers use ANOVA instead of multiple t-tests, and adjust α (for example, with a Bonferroni correction) when running several comparisons.

## Tests for comparing means

### z-test {#z-test}
A test comparing a sample mean with a known population mean when the population standard deviation is known, or the sample is large (about 30 or more).

<span class="pt-example">PT example:</span> Comparing a clinic's average Berg Balance score with a published population norm with a known SD.

!!! tip "Exam tip"
    In practice the population SD is rarely known, so t-tests are used far more often.

### Independent t-test {#independent-t-test}
A parametric test comparing the means of two separate, unrelated groups on a continuous outcome.

<span class="pt-example">PT example:</span> Comparing mean pain reduction between a manual therapy group and an exercise group.

!!! tip "Exam tip"
    It assumes roughly normal data and similar variances in the two groups. Its nonparametric alternative is the [Mann-Whitney U](09-choosing-a-test.md#mann-whitney-u).

### Paired t-test {#paired-t-test}
A parametric test comparing two related means, such as the same participants measured twice or matched pairs.

<span class="pt-example">PT example:</span> Comparing patients' knee extension strength before and after 8 weeks of training.

!!! tip "Exam tip"
    "Same people, two measurements" points to a paired (dependent) t-test. Its nonparametric alternative is the [Wilcoxon signed-rank test](09-choosing-a-test.md#wilcoxon-signed-rank).

### One-way ANOVA {#one-way-anova}
A parametric test comparing the means of three or more independent groups defined by one independent variable.

<span class="pt-example">PT example:</span> Comparing 6-minute walk improvement among aquatic, land-based, and no-exercise groups.

!!! tip "Exam tip"
    One independent variable with three or more levels points to one-way ANOVA. The result is an F statistic. A significant F says the groups differ somewhere, not where; that takes [post hoc tests](#post-hoc-tests).

### Post hoc tests {#post-hoc-tests}
Follow-up comparisons run after a significant ANOVA to find which specific groups differ, while controlling familywise error.

<span class="pt-example">PT example:</span> After a significant ANOVA, a Tukey test shows that aquatic and land-based groups both beat no exercise but don't differ from each other.

!!! tip "Exam tip"
    Common post hoc tests: Tukey, Bonferroni, Scheffé.

### Two-way (factorial) ANOVA {#two-way-anova}
An ANOVA with two independent variables (factors), testing each factor's main effect and whether they interact.

<span class="pt-example">PT example:</span> Testing the effects of exercise type (aquatic vs land) and frequency (2 vs 3 times a week) on function, and whether the best frequency depends on the type.

!!! tip "Exam tip"
    An **interaction** means the effect of one factor depends on the level of the other. When an interaction is significant, interpret it before the main effects.

### Repeated measures ANOVA {#repeated-measures-anova}
An ANOVA comparing three or more measurements taken on the same participants, such as across several time points.

<span class="pt-example">PT example:</span> Comparing pain scores at baseline, 6 weeks and 12 weeks in the same patients.

!!! tip "Exam tip"
    It is the three-or-more-time-points version of the paired t-test. Its nonparametric alternative is the [Friedman test](09-choosing-a-test.md#friedman-test).

### Mixed-design ANOVA {#mixed-design-anova}
An ANOVA with one between-subjects factor (such as treatment group) and one within-subjects factor (such as time), used when two or more groups are each measured repeatedly; also called a split-plot ANOVA.

<span class="pt-example">PT example:</span> A trial measures disability at baseline, 6 weeks and 12 weeks in a manual therapy group and an exercise group.

!!! tip "Exam tip"
    The key result is the **group × time interaction**. A significant interaction means the groups changed differently over time, which is the treatment effect. A main effect of time alone only shows that everyone changed. Many recent trials analyze this design with linear mixed models, which answer the same question.

### ANCOVA {#ancova}
Analysis of covariance: an ANOVA that statistically adjusts group means for one or more [covariates](02-variables-and-measurement.md#covariate) related to the outcome.

<span class="pt-example">PT example:</span> Comparing final 6-minute walk distance between two programs after adjusting for each participant's baseline distance.

!!! tip "Exam tip"
    ANCOVA removes variation due to the covariate, which increases power and corrects for baseline differences between groups.
