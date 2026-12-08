# Module 4: Organizing and displaying data

Raw data become useful once they are organized and shown. This module covers frequency distributions and the main graph types: what each shows, what kind of data it needs, and when to use it.

!!! info "Related activity"
    Explore a real scatterplot in the [Grip Strength Explorer](https://docdochoggarth.github.io/Clinical_Stats/grip_strength_explorer.html).

## Choosing a graph at a glance

| Your data | Your question | Use |
| --- | --- | --- |
| Categories (nominal or ordinal) | How many in each category? | Bar graph or Pareto chart |
| Categories | What share of the whole is each? | Pie chart (3 to 7 categories) |
| One continuous variable | What is the shape of the distribution? | Histogram, stem-and-leaf plot, or frequency polygon |
| One continuous variable, several groups | How do the groups compare? | Box plots side by side |
| A value measured repeatedly over time | How did it change? | Line graph or time series graph |
| Two continuous variables | Are they related? | Scatterplot |
| A running total | How many fall at or below each value? | Cumulative frequency graph (ogive) |

## Organizing data

### Frequency distribution {#frequency-distribution}
A table that lists each value or class of a variable and how many times it occurs.

<span class="pt-example">PT example:</span> A table showing that of 50 patients, 12 rated their pain 0–2, 20 rated it 3–5, 14 rated it 6–8, and 4 rated it 9–10.

!!! tip "Exam tip"
    A frequency distribution is the first step toward a histogram and toward seeing a distribution's [shape](07-descriptive-statistics.md#skewness).

### Categorical frequency distribution {#categorical-frequency-distribution}
A frequency distribution for nominal or ordinal data that lists each category with its count and, often, its percentage.

<span class="pt-example">PT example:</span> Referral source for 200 new patients: physician 110 (55%), direct access 60 (30%), chiropractor 20 (10%), other 10 (5%).

!!! tip "Exam tip"
    Displayed with bar graphs or pie charts, not histograms.

### Grouped frequency distribution {#grouped-frequency-distribution}
A frequency distribution for quantitative data with many possible values, which bins the data into equal-width classes.

<span class="pt-example">PT example:</span> 6-minute walk distances for 80 patients grouped into classes of 200–249 m, 250–299 m, 300–349 m, and so on.

!!! tip "Exam tip"
    Classes must be [exhaustive and mutually exclusive](02-variables-and-measurement.md#exhaustive-mutually-exclusive), and usually 5 to 20 classes work best.

## Graphs for categories

### Bar graph {#bar-graph}
A graph that shows a count or value for each category as a separate bar, with gaps between bars.

<span class="pt-example">PT example:</span> Bars showing the number of patients seen for each body region: lumbar, cervical, shoulder, knee, ankle.

!!! tip "Exam tip"
    Bars have **gaps** because the categories are separate. A double bar graph compares two groups across the same categories.

### Pareto chart {#pareto-chart}
A bar graph with the categories sorted from most to least frequent, often with a line showing the cumulative percentage.

<span class="pt-example">PT example:</span> Reasons for missed appointments, sorted: transportation, cost, scheduling conflict, illness, forgot.

!!! tip "Exam tip"
    A Pareto chart shows which few categories account for most of the problem: the place to start a quality-improvement project.

### Pie chart {#pie-chart}
A circle divided into slices, each showing a category's share of the whole.

<span class="pt-example">PT example:</span> The share of a clinic's caseload by payer: Medicare 40%, commercial 35%, Medicaid 15%, self-pay 10%.

!!! tip "Exam tip"
    Use only when the slices add up to a meaningful whole and there are few categories. Comparing two pies is hard; use bars instead.

### Pictograph {#pictograph}
A graph that uses repeated icons to stand for quantities, with a key giving the value of each icon.

<span class="pt-example">PT example:</span> A patient handout in which each walking-figure icon stands for 10 falls prevented.

!!! tip "Exam tip"
    It is eye-catching but imprecise, since partial icons are hard to read. Better suited to patient education than research reports.

### Map chart {#map-chart}
A map whose regions are shaded according to the value of a variable, with a color key.

<span class="pt-example">PT example:</span> A U.S. map shaded by number of PTs per 10,000 residents in each state.

!!! tip "Exam tip"
    Map charts show geographic patterns well, but large regions draw the eye regardless of their values.

## Graphs for one quantitative variable

### Line plot {#line-plot}
A number line with a mark (such as an X or dot) placed above each data value; also called a dot plot.

<span class="pt-example">PT example:</span> Plotting the number of exercise sessions completed by each of 20 patients in a home program.

!!! tip "Exam tip"
    Good for small data sets (under about 50 values): you can see every value, gaps, clusters, and outliers.

### Stem-and-leaf plot {#stem-and-leaf-plot}
A display that splits each value into a stem (leading digits) and a leaf (last digit), listing leaves in rows beside their stems.

<span class="pt-example">PT example:</span> Knee flexion values of 98, 105, 110, 112 and 118 degrees become three rows: `9 | 8`, `10 | 5`, and `11 | 0 2 8`.

!!! tip "Exam tip"
    It shows the shape like a histogram, but keeps every original value.

### Histogram {#histogram}
A graph of a grouped frequency distribution for continuous data, with bars for adjoining classes that touch, showing the shape of the distribution.

<span class="pt-example">PT example:</span> A histogram of gait speeds for 150 older adults shows most clustered around 1.0 m/s with a tail toward slower speeds.

!!! tip "Exam tip"
    Histogram bars **touch** because the classes are continuous. Bar graph bars do not. This is a frequent exam distinction.

### Frequency polygon {#frequency-polygon}
A line graph made by plotting each class's frequency at the class midpoint and joining the points, closed off at zero on both ends.

<span class="pt-example">PT example:</span> Two frequency polygons on one graph compare the distribution of Berg Balance Scale scores for fallers and non-fallers.

!!! tip "Exam tip"
    It shows the same information as a histogram, but makes it easier to overlay and compare two distributions.

### Cumulative frequency graph {#ogive}
A line graph, also called an ogive, showing how many values fall at or below each class boundary.

<span class="pt-example">PT example:</span> An ogive of Timed Up and Go times shows that 80% of patients finished in under 14 seconds.

!!! tip "Exam tip"
    Ogives are used to read off [percentiles](07-descriptive-statistics.md#percentile), and they always rise from left to right.

### Box plot {#box-plot}
A graph of the five-number summary (minimum, first quartile, median, third quartile, maximum), drawn as a box from Q1 to Q3 with a line at the median and whiskers to the extremes, with outliers often marked separately.

<span class="pt-example">PT example:</span> Side-by-side box plots compare length of stay after hip replacement across three hospitals.

!!! tip "Exam tip"
    The box holds the middle 50% of values: its length is the [interquartile range](07-descriptive-statistics.md#interquartile-range). A median off-center in the box signals skew.

## Graphs for change and relationships

### Line graph {#line-graph}
A graph that plots values as points and connects them with lines, usually to show change across time or ordered conditions.

<span class="pt-example">PT example:</span> Mean pain scores at baseline, 2, 4, 8 and 12 weeks for an exercise group and a control group.

!!! tip "Exam tip"
    The connecting lines imply continuity, so use them only when the x-axis is ordered (time, dose).

### Time series graph {#time-series-graph}
A line graph of one variable measured at regular time intervals, used to show trends, cycles, and sudden changes.

<span class="pt-example">PT example:</span> Monthly fall rates on a rehab unit for 3 years, with a marker where a new fall-prevention program started.

!!! tip "Exam tip"
    [Single-subject (A-B-A) designs](03-study-design-and-sampling.md#single-subject-design) in PT are read as time series graphs: compare the trend during baseline with the trend during intervention.

### Scatterplot {#scatterplot}
A graph that plots each participant as a point using two continuous variables, one on each axis, to show whether and how they are related.

<span class="pt-example">PT example:</span> Forearm circumference on the x-axis and grip strength on the y-axis for 40 participants, showing points rising from lower left to upper right.

!!! tip "Exam tip"
    Upward drift = positive [correlation](06-validity-and-reliability.md#pearson-correlation); downward = negative; a shapeless cloud = little or none. Always look at the scatterplot before trusting *r*: a curved pattern can produce an *r* near 0.
