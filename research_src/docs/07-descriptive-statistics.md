# Module 7: Descriptive statistics and the normal distribution

Descriptive statistics turn a pile of numbers into a few values a reader can grasp. This module covers center, spread, shape, and position, then the normal curve and how confidence intervals estimate a population value from a sample.

!!! info "Related activity"
    Review distributions and confidence intervals in [Interpreting PT Research](https://docdochoggarth.github.io/Clinical_Stats/IntroToStats.html).

## The data set used on this page

Knee flexion range of motion (degrees) for 7 patients, 6 weeks after total knee replacement:

**98, 105, 110, 112, 112, 118, 125**

## Describing data

### Descriptive statistics {#descriptive-statistics}
Statistics that organize and summarize the data actually collected, without generalizing beyond them.

<span class="pt-example">PT example:</span> "The 7 patients had a mean knee flexion of 111 degrees (SD 9)."

!!! tip "Exam tip"
    Descriptive statistics describe the sample. [Inferential statistics](08-inferential-statistics.md#inferential-statistics) draw conclusions about the population.

### Univariate analysis {#univariate-analysis}
Analysis of one variable at a time, describing its center, spread, and shape.

<span class="pt-example">PT example:</span> Reporting the mean, SD and range of knee flexion before looking at how it relates to age.

!!! tip "Exam tip"
    Bivariate analysis looks at two variables together, as in correlation.

## Center

### Measures of central tendency {#central-tendency}
Single values that describe where the middle or most typical value of a data set lies: the mean, median, and mode.

<span class="pt-example">PT example:</span> For the knee data, the mean is 111.4, the median is 112, and the mode is 112.

!!! tip "Exam tip"
    Which measure to use depends on the level of measurement and the shape of the distribution.

### Mean {#mean}
The arithmetic average: the sum of all values divided by the number of values.

\[
\bar{x} = \frac{\sum x}{n} = \frac{780}{7} = 111.4^\circ
\]

<span class="pt-example">PT example:</span> The mean knee flexion is 111.4 degrees.

!!! tip "Exam tip"
    The mean uses every value, so a single extreme value pulls it toward the tail. Use it for interval or ratio data that are roughly symmetric.

### Median {#median}
The middle value when the data are in order, with half the values above it and half below; with an even count, the average of the two middle values.

<span class="pt-example">PT example:</span> The 4th of the 7 ordered knee values is 112 degrees.

!!! tip "Exam tip"
    The median resists outliers, so use it for ordinal data and for skewed interval or ratio data such as length of stay or cost.

### Mode {#mode}
The value that occurs most often.

<span class="pt-example">PT example:</span> 112 degrees appears twice, so it is the mode. For nominal data such as diagnosis, the mode is the most common diagnosis.

!!! tip "Exam tip"
    The mode is the only measure of center that works for nominal data. A distribution can have more than one mode.

## Spread

### Measures of variability {#variability}
Values that describe how spread out the data are: the range, interquartile range, variance, and standard deviation.

<span class="pt-example">PT example:</span> Two clinics both have a mean knee flexion of 111 degrees, but one ranges from 105 to 118 and the other from 80 to 135.

!!! tip "Exam tip"
    Always report a measure of spread alongside a measure of center.

### Range {#range}
The difference between the largest and smallest values.

<span class="pt-example">PT example:</span> 125 − 98 = 27 degrees.

!!! tip "Exam tip"
    Easy to calculate, but based only on the two most extreme values, so a single outlier distorts it.

### Interquartile range (IQR) {#interquartile-range}
The spread of the middle 50% of the data: the third quartile minus the first quartile.

<span class="pt-example">PT example:</span> With Q1 = 107.5 and Q3 = 115 degrees, the IQR is 7.5 degrees.

!!! tip "Exam tip"
    Report the median with the IQR, and the mean with the SD.

### Variance {#variance}
The average squared distance of each value from the mean. For a sample, the sum of squared deviations is divided by *n* − 1.

\[
s^2 = \frac{\sum (x - \bar{x})^2}{n - 1} = \frac{451.7}{6} = 75.3 \text{ degrees}^2
\]

<span class="pt-example">PT example:</span> The knee data have a variance of 75.3 squared degrees.

!!! tip "Exam tip"
    Variance is in squared units, which are hard to interpret. Its square root, the SD, is in the original units.

### Standard deviation (SD) {#standard-deviation}
The square root of the variance: roughly the typical distance of a value from the mean, in the original units.

\[
s = \sqrt{75.3} = 8.7^\circ
\]

<span class="pt-example">PT example:</span> Knee flexion was 111.4 ± 8.7 degrees.

!!! tip "Exam tip"
    A larger SD means more spread out data; a narrow, steep curve has a small SD. For a rough check, the range divided by 4 approximates the SD in bell-shaped data.

### Coefficient of variation {#coefficient-of-variation}
The standard deviation expressed as a percentage of the mean, used to compare spread across measures with different units or sizes.

\[
CV = \frac{s}{\bar{x}} \times 100\% = \frac{8.7}{111.4} \times 100\% = 7.8\%
\]

<span class="pt-example">PT example:</span> Comparing the variability of grip strength (kg) with gait speed (m/s) across the same patients.

!!! tip "Exam tip"
    A lower CV means more consistent measurements relative to their size.

## Shape

### Symmetric distribution {#symmetric-distribution}
A distribution whose left and right halves are mirror images, so the mean and median are equal.

<span class="pt-example">PT example:</span> Height of adult women in a large sample.

!!! tip "Exam tip"
    In a symmetric, single-peaked distribution, mean = median = mode.

### Skewness {#skewness}
A measure of a distribution's asymmetry, named for the side with the longer tail.

<span class="pt-example">PT example:</span> Length of hospital stay is usually skewed: most patients stay a few days, and a few stay for weeks.

!!! tip "Exam tip"
    **The tail tells the tale.** The skew is named for where the tail points, not where the bulk of the data sits.

### Positively skewed distribution {#positive-skew}
A distribution with a long tail to the right (toward high values), with most values bunched at the low end; also called right-skewed.

<span class="pt-example">PT example:</span> Number of PT visits per patient: most patients have 6 to 10, and a few have 40 or more.

!!! tip "Exam tip"
    Order from left to right: mode < median < mean. The mean is pulled toward the long right tail.

### Negatively skewed distribution {#negative-skew}
A distribution with a long tail to the left (toward low values), with most values bunched at the high end; also called left-skewed.

<span class="pt-example">PT example:</span> Discharge FIM scores in a rehab unit where most patients score near the top and a few score very low.

!!! tip "Exam tip"
    Order from left to right: mean < median < mode. Ceiling effects produce negative skew.

## Position

### Percentile {#percentile}
The value below which a given percentage of the data fall.

<span class="pt-example">PT example:</span> A child whose gross motor score is at the 10th percentile scored higher than only 10% of children the same age.

!!! tip "Exam tip"
    The 90th percentile means scoring higher than 90% of others, not answering 90% correctly. A score at the 95th percentile is in the top 5%.

### Quartiles {#quartiles}
The three values that divide ordered data into four equal parts: Q1 (25th percentile), Q2 (50th percentile, the median), and Q3 (75th percentile).

<span class="pt-example">PT example:</span> For the knee data, Q1 = 107.5, Q2 = 112, and Q3 = 115 degrees.

!!! tip "Exam tip"
    The quartiles, minimum and maximum make up the five-number summary shown in a [box plot](04-organizing-and-displaying-data.md#box-plot).

### z-score {#z-score}
The number of standard deviations a value lies above or below the mean.

\[
z = \frac{x - \bar{x}}{s}
\]

<span class="pt-example">PT example:</span> If normal-population knee flexion averages 140 degrees (SD 12), a patient with 110 degrees has z = (110 − 140) / 12 = −2.5: far below typical.

!!! tip "Exam tip"
    z-scores let you compare scores from different tests on one scale. A z of ±2 or beyond is unusual (outside the middle 95%).

## The normal distribution

### Normal distribution {#normal-distribution}
A symmetric, bell-shaped theoretical distribution, fully described by its mean and standard deviation, in which values cluster around the mean and taper off evenly in both tails.

<span class="pt-example">PT example:</span> Gait speeds of healthy adults aged 40 to 49 roughly follow a normal curve.

!!! tip "Exam tip"
    In a normal distribution the mean, median and mode are equal, and the tails never touch the x-axis. No real data set is perfectly normal.

### Empirical rule {#empirical-rule}
In a normal distribution, about 68% of values fall within 1 SD of the mean, about 95% within 2 SD, and about 99.7% within 3 SD.

<span class="pt-example">PT example:</span> If healthy adult gait speed has a mean of 1.3 m/s and SD of 0.15 m/s, about 95% of healthy adults walk between 1.0 and 1.6 m/s.

!!! tip "Exam tip"
    Memorize **68–95–99.7**. Exactly 95% falls within 1.96 SD, which is where the 1.96 in confidence intervals comes from.

### Standard normal distribution {#standard-normal-distribution}
The normal distribution with a mean of 0 and a standard deviation of 1: the distribution of z-scores.

<span class="pt-example">PT example:</span> Converting every patient's 6-minute walk distance to a z-score places them all on the standard normal curve.

!!! tip "Exam tip"
    Tables of the standard normal (z) curve give the area, or probability, beyond any z-score.

### Parametric statistics {#parametric-statistics}
Statistical tests that assume the data come from a population with a particular distribution, usually normal, and are measured on an interval or ratio scale.

<span class="pt-example">PT example:</span> A t-test comparing mean grip strength between two groups, where grip strength is roughly normal in each.

!!! tip "Exam tip"
    Parametric tests (t-test, ANOVA, Pearson *r*) are more powerful when their assumptions hold. Choose based on the data's level of measurement and distribution, not on whether they come from a sample or a population.

### Nonparametric statistics {#nonparametric-statistics}
Statistical tests that make few or no assumptions about the population's distribution, usually by analyzing ranks; used for ordinal data, skewed data, or small samples.

<span class="pt-example">PT example:</span> Comparing Modified Ashworth Scale scores between two groups with a [Mann-Whitney U test](09-choosing-a-test.md#mann-whitney-u).

!!! tip "Exam tip"
    Every common parametric test has a nonparametric partner. See [Module 9](09-choosing-a-test.md).

## Estimating from samples

### Sampling error {#sampling-error}
The natural difference between a sample statistic and the true population parameter, caused by chance in which individuals were sampled.

<span class="pt-example">PT example:</span> Three different random samples of 30 patients from the same clinic give mean knee flexion values of 109, 113 and 111 degrees.

!!! tip "Exam tip"
    Sampling error is random and shrinks as samples get larger. [Bias](03-study-design-and-sampling.md#bias) is systematic and does not.

### Standard error of the mean (SEM) {#standard-error-of-the-mean}
The standard deviation of the sampling distribution of the mean: how much sample means would vary from sample to sample.

\[
SE_{\bar{x}} = \frac{s}{\sqrt{n}}
\]

<span class="pt-example">PT example:</span> With SD = 60 m and n = 36 patients, the standard error of the mean 6-minute walk change is 60 / 6 = 10 m.

!!! tip "Exam tip"
    SD describes the spread of individuals; standard error describes the precision of the mean. Quadrupling the sample size halves the standard error. (Different from the [standard error of measurement](06-validity-and-reliability.md#sem), which shares the abbreviation.)

### Point estimate {#point-estimate}
A single value from a sample used as the best guess of a population parameter.

<span class="pt-example">PT example:</span> The sample's mean improvement of 45 m on the 6-minute walk test.

!!! tip "Exam tip"
    A point estimate alone hides its uncertainty. Report it with a confidence interval.

### Confidence interval (CI) {#confidence-interval}
A range of values, calculated from sample data, that is likely to contain the true population parameter at a stated level of confidence.

\[
\bar{x} \pm z \times SE \qquad (z = 1.96 \text{ for } 95\%)
\]

<span class="pt-example">PT example:</span> Mean improvement 45 m, standard error 10 m: 95% CI = 45 ± 1.96 × 10 = 25 to 65 m. (With n = 36, a t multiplier of 2.03 gives 25 to 65 m as well.) The true mean improvement is plausibly anywhere from 25 to 65 m.

!!! tip "Exam tip"
    Narrower CI = more precise estimate (larger samples narrow it). If a 95% CI for a **difference** includes 0, the difference is not statistically significant at α = 0.05. If the CI's lower end exceeds the [MCID](06-validity-and-reliability.md#mcid), the effect is both real and clinically meaningful.

### Confidence level {#confidence-level}
The percentage of confidence intervals, built the same way from many repeated samples, that would contain the true parameter; commonly 90%, 95%, or 99%.

<span class="pt-example">PT example:</span> A 99% CI for the knee data is wider than the 95% CI, because more confidence requires a wider net.

!!! tip "Exam tip"
    Higher confidence = wider interval. A 95% confidence level matches α = 0.05.

### t distribution {#t-distribution}
A family of symmetric, bell-shaped distributions with heavier tails than the normal curve, used for confidence intervals and tests when the population SD is unknown and estimated from the sample.

<span class="pt-example">PT example:</span> A CI for mean grip strength from 15 patients uses a t multiplier of 2.14 rather than 1.96.

!!! tip "Exam tip"
    The shape depends on the [degrees of freedom](#degrees-of-freedom). As the sample size grows, the t distribution approaches the normal curve, and above about 30 the two are very close.

### Degrees of freedom {#degrees-of-freedom}
The number of values in a calculation that are free to vary once certain statistics, such as the mean, are fixed; for one sample mean it is *n* − 1.

<span class="pt-example">PT example:</span> If 5 patients' scores must average 10, four scores can be anything, but the fifth is then fixed so the total is 50: df = 4.

!!! tip "Exam tip"
    Degrees of freedom pick which t or chi-square curve to use, and appear in results as, for example, t(34) = 2.5.

### Chi-square distribution {#chi-square-distribution}
A family of right-skewed distributions, defined by degrees of freedom, used for confidence intervals around a variance and for chi-square tests of categorical data.

<span class="pt-example">PT example:</span> Building a confidence interval for the variance of goniometric measurements to judge their consistency.

!!! tip "Exam tip"
    Chi-square values can't be negative, and the curve becomes more symmetric as degrees of freedom increase.
