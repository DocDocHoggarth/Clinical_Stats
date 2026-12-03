# Module 2: Variables and measurement

Every study measures something in someone. This module covers who is studied (populations and samples), what is measured (variables), and how the type of measurement limits which statistics you can use.

## Who is studied

### Population {#population}
The entire group of people (or things) a researcher wants to draw conclusions about.

<span class="pt-example">PT example:</span> All adults in the United States who have had an ACL reconstruction in the past year.

!!! tip "Exam tip"
    Researchers almost never measure a whole population. They measure a sample and use inferential statistics to generalize.

### Sample {#sample}
The subset of the population that is actually measured in a study.

<span class="pt-example">PT example:</span> 84 patients recruited from four sports medicine clinics after ACL reconstruction.

!!! tip "Exam tip"
    A sample is only useful if it represents its population. How it was chosen (see [sampling methods](03-study-design-and-sampling.md#random-sampling)) matters as much as its size.

### Parameter {#parameter}
A number that describes a characteristic of a whole population, usually written with a Greek letter (for example μ for the mean, σ for the standard deviation).

<span class="pt-example">PT example:</span> The true average knee flexion of everyone 6 weeks after total knee replacement is a parameter. No one knows it exactly.

!!! tip "Exam tip"
    **P**arameter goes with **P**opulation; **S**tatistic goes with **S**ample.

### Statistic {#statistic}
A number calculated from a sample, usually written with a Latin letter (for example x̄ for the mean, s for the standard deviation), used to estimate a parameter.

<span class="pt-example">PT example:</span> The mean knee flexion of 40 patients in one clinic, 6 weeks after knee replacement, is a statistic that estimates the population parameter.

!!! tip "Exam tip"
    Statistics vary from sample to sample. That variation is [sampling error](07-descriptive-statistics.md#sampling-error).

### Prevalence {#prevalence}
The proportion of a population that has a condition at a given point (or period) in time, counting both new and existing cases.

\[
\text{Prevalence} = \frac{\text{people with the condition now}}{\text{total population}}
\]

<span class="pt-example">PT example:</span> If 300 of 1,000 adults over 65 in a community report knee osteoarthritis today, the prevalence is 30%.

!!! tip "Exam tip"
    Prevalence is a snapshot. It also sets the [pretest probability](05-diagnostic-accuracy.md#pretest-probability) of a diagnosis and drives [predictive values](05-diagnostic-accuracy.md#positive-predictive-value).

### Incidence {#incidence}
The rate at which new cases of a condition develop in an at-risk population over a defined period.

\[
\text{Incidence} = \frac{\text{new cases during the period}}{\text{people at risk at the start}}
\]

<span class="pt-example">PT example:</span> Of 500 female collegiate soccer players without a prior ACL injury, 10 tear their ACL during one season: an incidence of 2% per season.

!!! tip "Exam tip"
    Incidence counts only **new** cases, so it measures risk. Prevalence counts **all** current cases, so it measures burden.

## What is measured

### Variable {#variable}
Any characteristic that can take more than one value or category across people or over time.

<span class="pt-example">PT example:</span> Age, grip strength, diagnosis, and pain rating are all variables in a hand therapy study.

!!! tip "Exam tip"
    If it never changes within the study (for example, every participant is female), it is a constant, not a variable.

### Data {#data}
The actual values recorded for each variable: the measurements or observations themselves.

<span class="pt-example">PT example:</span> 32 kg, 28 kg and 41 kg are data for the variable "grip strength."

!!! tip "Exam tip"
    "Data" is plural: one value is a datum.

### Exhaustive and mutually exclusive categories {#exhaustive-mutually-exclusive}
Categories are exhaustive when every possible response fits somewhere, and mutually exclusive when no response fits in more than one place.

<span class="pt-example">PT example:</span> Age groups "18–30, 30–45, 45+" are not mutually exclusive, because a 30-year-old fits two groups. "18–29, 30–44, 45 and older" fixes that.

!!! tip "Exam tip"
    Check survey and intake-form answer options for both properties. Overlapping or missing categories are a common design flaw.

### Qualitative variable {#qualitative-variable}
A variable whose values are categories or labels rather than amounts; also called a categorical variable.

<span class="pt-example">PT example:</span> Type of stroke (ischemic or hemorrhagic), affected side, and insurance type.

!!! tip "Exam tip"
    Qualitative variables are summarized with counts and percentages, not means.

### Quantitative variable {#quantitative-variable}
A variable whose values are numbers that represent an amount and can be ordered.

<span class="pt-example">PT example:</span> Gait speed in m/s, number of falls in the past year, and knee flexion in degrees.

!!! tip "Exam tip"
    Quantitative variables are either [discrete](#discrete-variable) or [continuous](#continuous-variable).

### Discrete variable {#discrete-variable}
A quantitative variable that can take only separate, countable values, usually whole numbers.

<span class="pt-example">PT example:</span> Number of falls in the past 6 months, or number of PT visits attended.

!!! tip "Exam tip"
    Ask "can it be 2.5?" If not, it is discrete.

### Continuous variable {#continuous-variable}
A quantitative variable that can take any value within a range, limited only by the precision of the instrument.

<span class="pt-example">PT example:</span> Gait speed (0.82 m/s, 0.825 m/s…), body temperature, and time to complete the Timed Up and Go.

!!! tip "Exam tip"
    Continuous data are recorded in rounded units, but the underlying quantity can be split infinitely.

## Levels of measurement

The level of measurement decides which math is meaningful, and therefore which statistics you may use.

| Level | Categories? | Ordered? | Equal intervals? | True zero? | PT examples |
| --- | --- | --- | --- | --- | --- |
| Nominal | Yes | No | No | No | Diagnosis, sex, affected side |
| Ordinal | Yes | Yes | No | No | Manual muscle test grade, Functional Independence Measure items, pain rated none/mild/moderate/severe |
| Interval | Yes | Yes | Yes | No | Temperature in °C or °F, calendar year |
| Ratio | Yes | Yes | Yes | Yes | Gait speed, force, range of motion in degrees, age |

### Nominal scale {#nominal-scale}
A level of measurement that sorts data into named categories with no order.

<span class="pt-example">PT example:</span> Primary diagnosis coded as 1 = low back pain, 2 = neck pain, 3 = shoulder pain. The numbers are labels only.

!!! tip "Exam tip"
    The only average that makes sense for nominal data is the [mode](07-descriptive-statistics.md#mode). Analyze with counts and [chi-square](09-choosing-a-test.md#chi-square-test).

### Ordinal scale {#ordinal-scale}
A level of measurement whose categories have a rank order, but the distances between ranks are not known to be equal.

<span class="pt-example">PT example:</span> Manual muscle testing grades. The difference between grades 4 and 5 is not the same amount of force as between grades 1 and 2.

!!! tip "Exam tip"
    Ordinal data call for the median and [nonparametric tests](07-descriptive-statistics.md#nonparametric-statistics). Most patient-rated scales are ordinal.

### Interval scale {#interval-scale}
A level of measurement with equal distances between values but no true zero, so ratios are not meaningful.

<span class="pt-example">PT example:</span> Skin temperature in °C. 20 °C is not "twice as warm" as 10 °C, because 0 °C does not mean no heat.

!!! tip "Exam tip"
    You can add and subtract interval data, but not multiply or divide them.

### Ratio scale {#ratio-scale}
A level of measurement with equal intervals and a true zero, where zero means none of the quantity, so ratios are meaningful.

<span class="pt-example">PT example:</span> Grip strength: 40 kg is twice 20 kg, and 0 kg means no force.

!!! tip "Exam tip"
    Most physical measures (force, distance, time, degrees of motion) are ratio. Interval and ratio data both suit [parametric tests](07-descriptive-statistics.md#parametric-statistics) when roughly normal.

## The role a variable plays

### Independent variable {#independent-variable}
The variable the researcher manipulates or uses to define groups, thought of as the cause.

<span class="pt-example">PT example:</span> In a study of iontophoresis for lateral epicondylalgia, the treatment (iontophoresis vs sham) is the independent variable.

!!! tip "Exam tip"
    The independent variable's **levels** are its groups or conditions. Two levels suggests a t-test; three or more suggests ANOVA.

### Dependent variable {#dependent-variable}
The outcome the researcher measures to see whether it changes with the independent variable.

<span class="pt-example">PT example:</span> In the iontophoresis study, pain-free grip strength and pain rating are the dependent variables.

!!! tip "Exam tip"
    The dependent variable **depends** on the intervention. It is what you measure, not what you give.

### Confounding variable {#confounding-variable}
A variable outside the study's focus that is related to both the independent and dependent variables, so it can create or hide an apparent effect.

<span class="pt-example">PT example:</span> If patients who chose aquatic therapy were also younger than those who chose land-based therapy, age could explain their better outcomes rather than the water.

!!! tip "Exam tip"
    [Random assignment](03-study-design-and-sampling.md#random-assignment) is the best protection against confounders, including ones nobody measured.

### Covariate {#covariate}
A variable, usually continuous, that is related to the outcome and is measured so its influence can be statistically adjusted for.

<span class="pt-example">PT example:</span> Baseline 6-minute walk distance is measured and adjusted for when comparing two exercise programs, because people who start higher tend to finish higher.

!!! tip "Exam tip"
    Adjusting for a covariate is what [ANCOVA](08-inferential-statistics.md#ancova) does.

### Controlled variable {#controlled-variable}
A variable the researcher deliberately holds constant so it cannot influence the outcome.

<span class="pt-example">PT example:</span> All participants are tested at the same time of day, by the same examiner, with the same dynamometer.

!!! tip "Exam tip"
    Controlling variables improves internal validity but can narrow how far the results generalize.

### Random variable {#random-variable}
A variable whose value for any one case is determined by chance, so it can be described only with probabilities.

<span class="pt-example">PT example:</span> Which group the next enrolled participant lands in under random assignment.

!!! tip "Exam tip"
    In statistics, "random" means governed by probability, not haphazard.
