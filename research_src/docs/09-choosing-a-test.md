# Module 9: Choosing a statistical test

The right test follows from three questions: what you are asking (difference, relationship, or prediction), what kind of data the outcome is, and how the groups are formed. This module gives a decision guide and defines the tests not covered in earlier modules.

!!! info "Related activity"
    Apply regression to a return-to-sport caseload in [The RTS Consult](https://docdochoggarth.github.io/Clinical_Stats/acl_regression_activity.html).

## Decision guide

```mermaid
flowchart TD
    Q{What is the question?}
    Q -->|Is there a difference between groups or times?| D{What type is the outcome?}
    Q -->|Are two variables related?| R{What type are the variables?}
    Q -->|Can one or more variables predict an outcome?| P{What type is the outcome?}

    D -->|Categories: counts in each group| CHI[Chi-square test]
    D -->|Continuous and roughly normal| N{How many groups or time points?}
    D -->|Ordinal, or skewed continuous| NP{How many groups or time points?}

    N -->|2 separate groups| IT[Independent t-test]
    N -->|2 measures on the same people| PT[Paired t-test]
    N -->|3+ separate groups| AN[One-way ANOVA]
    N -->|3+ measures on the same people| RM[Repeated measures ANOVA]
    N -->|2+ independent variables| TW[Two-way ANOVA]
    N -->|2+ groups, each measured over time| MX[Mixed-design ANOVA]

    NP -->|2 separate groups| MW[Mann-Whitney U]
    NP -->|2 measures on the same people| WS[Wilcoxon signed-rank]
    NP -->|3+ separate groups| KW[Kruskal-Wallis]
    NP -->|3+ measures on the same people| FR[Friedman test]

    R -->|Both interval/ratio and roughly normal| PE[Pearson r]
    R -->|Ordinal, or skewed| SP[Spearman rho]
    R -->|Agreement between raters or sessions| REL[ICC or kappa]

    P -->|Continuous, one predictor| LR[Simple linear regression]
    P -->|Continuous, several predictors| MR[Multiple regression]
    P -->|Yes/no outcome| LOG[Logistic regression]
```

## Parametric tests and their nonparametric partners

| Design | Parametric test (interval/ratio, roughly normal) | Nonparametric alternative (ordinal or skewed) |
| --- | --- | --- |
| 2 independent groups | [Independent t-test](08-inferential-statistics.md#independent-t-test) | [Mann-Whitney U](#mann-whitney-u) |
| 2 related measures | [Paired t-test](08-inferential-statistics.md#paired-t-test) | [Wilcoxon signed-rank](#wilcoxon-signed-rank) |
| 3+ independent groups | [One-way ANOVA](08-inferential-statistics.md#one-way-anova) | [Kruskal-Wallis](#kruskal-wallis) |
| 3+ related measures | [Repeated measures ANOVA](08-inferential-statistics.md#repeated-measures-anova) | [Friedman test](#friedman-test) |
| Relationship between 2 variables | [Pearson r](06-validity-and-reliability.md#pearson-correlation) | [Spearman rho](06-validity-and-reliability.md#spearman-correlation) |

## Tests for differences in ranks and counts

### Mann-Whitney U test {#mann-whitney-u}
A nonparametric test comparing two independent groups by ranking all scores together and checking whether one group's ranks run consistently higher.

<span class="pt-example">PT example:</span> Comparing Modified Ashworth Scale scores between a group that received botulinum toxin plus stretching and a group that received stretching alone.

!!! tip "Exam tip"
    It is the nonparametric version of the independent t-test. Use it for ordinal outcomes or small, skewed samples.

### Wilcoxon signed-rank test {#wilcoxon-signed-rank}
A nonparametric test comparing two related measurements, such as before and after scores in the same people, using the ranks of the differences.

<span class="pt-example">PT example:</span> Comparing patients' pain ratings (ordinal) before and after a course of manual therapy.

!!! tip "Exam tip"
    It is the nonparametric version of the paired t-test.

### Kruskal-Wallis test {#kruskal-wallis}
A nonparametric test comparing three or more independent groups using ranks.

<span class="pt-example">PT example:</span> Comparing patient satisfaction ratings across three outpatient clinics.

!!! tip "Exam tip"
    It is the nonparametric version of one-way ANOVA. A significant result also needs follow-up comparisons.

### Friedman test {#friedman-test}
A nonparametric test comparing three or more related measurements on the same participants using ranks.

<span class="pt-example">PT example:</span> Comparing fatigue ratings in the same patients with multiple sclerosis at morning, midday and evening sessions.

!!! tip "Exam tip"
    It is the nonparametric version of repeated measures ANOVA.

### Chi-square test {#chi-square-test}
A nonparametric test of whether the distribution of counts across categories differs from what would be expected by chance, most often whether two categorical variables are associated.

<span class="pt-example">PT example:</span> Testing whether the proportion of patients who return to sport (yes/no) differs between those who had patellar tendon and hamstring ACL grafts.

!!! tip "Exam tip"
    Nominal outcome + counts in a table = chi-square. Each expected cell count should be at least 5. If not, use Fisher's exact test.

## Tests for prediction

### Simple linear regression {#linear-regression}
A method that fits a straight line to predict a continuous outcome (Y) from one predictor (X).

\[
\hat{Y} = a + bX
\]

where *a* is the intercept and *b* the slope, the change in Y for each one-unit increase in X.

<span class="pt-example">PT example:</span> Predicting peak grip strength from forearm circumference. If the fitted slope is 1.5 kg/cm, each extra centimeter of circumference predicts 1.5 kg more grip strength.

!!! tip "Exam tip"
    Correlation asks "are they related?" Regression asks "how much does Y change with X, and what Y should I predict?" Don't predict beyond the range of the original data.

### Multiple regression {#multiple-regression}
A regression that predicts a continuous outcome from two or more predictors at once, estimating each predictor's effect while holding the others constant.

<span class="pt-example">PT example:</span> Predicting days to return to sport after ACL reconstruction from age, quadriceps strength symmetry, and hop test performance.

!!! tip "Exam tip"
    R² is the proportion of variance in the outcome explained by all the predictors together.

### Logistic regression {#logistic-regression}
A regression method for predicting a two-category (yes/no) outcome from one or more predictors, reporting results as odds ratios.

<span class="pt-example">PT example:</span> Predicting whether an older adult will fall (yes/no) in the next year from gait speed, number of medications and fear of falling.

!!! tip "Exam tip"
    Yes/no outcome → logistic regression. [Clinical prediction rules](10-evidence-based-practice.md#clinical-prediction-rule) are often derived with it.
