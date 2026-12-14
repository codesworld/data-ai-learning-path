# Day 13 — Statistics for analysis and evaluation

## Status

**Not started.** Materials are prepared; no exercise has been run or checked, and no Olist result is recorded.

## Goal

Know when a number is trustworthy. Describe skewed data honestly, put an uncertainty interval around an estimate, test whether a difference could be chance, and size the effect — using simulation (bootstrap and permutation) so every method is something you can run and see, not a formula to memorise.

You will use this constantly later: in the AI track, "my new chunking raised faithfulness from 0.82 to 0.85 on 50 questions" is only a finding once you have an interval and a test (Phase 3), and model comparisons in Phase 6 need the same tools.

## Prerequisites

- [Day 10](../day-10/README.md) (NumPy, probability basics) and [Day 12](../day-12/README.md).
- NumPy and pandas only; SciPy is not needed (optional in the stretch).

## Estimated time

One study week (~10 h): ~4 h lesson and videos, ~4 h exercises, ~2 h applying them to Olist.

## Learning objectives

After this you can…
- Choose between mean and median for skewed data and report spread with quartiles.
- Explain sampling variability, the standard error and the central limit theorem — and show them by simulation.
- Build and correctly interpret a confidence interval (normal and bootstrap).
- Run a permutation test, interpret its p-value, and report an effect size next to it.
- Compare two systems on the *same* items with a paired bootstrap.
- Put an interval on a proportion with few observations (Wilson) and estimate a required sample size.
- Recognise multiple-comparison and confounding traps, including Simpson's paradox.

## Workflow

1. Read the concepts below; run [00-warmup.py](00-warmup.py) to watch the central limit theorem happen.
2. Solve [exercises.py](exercises.py); `python exercises.py` runs [checks.py](checks.py).
3. Compare with [reference_solutions.py](reference_solutions.py) only after an attempt.
4. Apply the methods to Olist (see *Apply to Olist*) and record actual results in [notes.md](notes.md).

## Concepts

### 1. Describe before you test

Olist delivery times are **right-skewed**: most orders arrive in 1–2 weeks, a few take months. The mean is pulled up by the long tail; the median is not. Report the median and the quartiles (Q1, Q3) for skewed data, and the interquartile range IQR = Q3 − Q1 as spread. A common outlier rule flags values below Q1 − 1.5·IQR or above Q3 + 1.5·IQR — flag them and investigate, do not silently delete.

Sample standard deviation divides by n − 1 (`ddof=1`), because the sample mean is itself estimated from the data.

### 2. A sample is one draw of many possible

The 99k Olist orders are a *sample* of what Olist's process produces. Draw a different month or a different set of customers and the mean changes. That spread of the estimate across possible samples is the **sampling distribution**, and its standard deviation is the **standard error**:

```math
SE(\bar{x}) = \frac{s}{\sqrt{n}}
```

Four times more data halves the standard error. The **central limit theorem** says that the sampling distribution of a mean is approximately normal for large enough n, *even when the data are skewed* — the warm-up shows this with simulated delivery times.

### 3. Confidence intervals

A 95% interval from the normal approximation is x̄ ± 1.96 · SE.

Correct reading: *if we repeated the sampling many times, 95% of intervals built this way would contain the true value.* Not: "there is a 95% probability the true value is in this particular interval". In practice: a narrow interval means a precise estimate; an interval that includes 0 (for a difference) means the data are compatible with no effect.

### 4. The bootstrap

When there is no easy formula (a median, a ratio, a difference of medians), simulate the sampling distribution from the data itself:

1. Draw n values **with replacement** from your sample.
2. Compute the statistic; repeat a few thousand times.
3. The 2.5th and 97.5th percentiles of those statistics are a 95% interval.

It works for almost any statistic and assumes only that your sample represents the population. Fix the random seed (`np.random.default_rng(seed)`) so results are reproducible.

### 5. Hypothesis tests and the permutation test

Question: suppose late orders average 2.6 review stars and on-time orders 4.3 (you will measure the real numbers). Could a gap that large arise by chance if lateness made no difference?

- **Null hypothesis**: the group label does not matter.
- **Permutation test**: if the label does not matter, shuffling it should produce gaps as large as the observed one fairly often. Shuffle many times and count.
- **p-value** = the share of shuffles with a gap at least as extreme as the observed one. Small p → the observed gap would be surprising under the null.

A p-value is **not** the probability that the null is true, and it says nothing about how big or important the effect is. With 100k orders, tiny differences become "significant". Always report an **effect size**, for example the difference in means with its interval, or Cohen's d (difference divided by the pooled standard deviation; roughly 0.2 small, 0.5 medium, 0.8 large).

### 6. Paired comparisons — how to compare two AI systems

When two systems answer the *same* 50 questions, compare them **question by question**: compute the 50 differences and bootstrap their mean. Pairing removes the variation between easy and hard questions, so it detects real improvements with far fewer questions than comparing two independent averages. This is the standard way to compare two RAG configurations or two prompts.

### 7. Proportions with few observations

Accuracy 45/50 = 90%. The simple interval p ± 1.96·√(p(1−p)/n) breaks down near 0% or 100% and for small n (it can go above 100%). The **Wilson interval** behaves well everywhere — use it for eval-set accuracies and small-group rates.

How many questions do you need? For a proportion near p and a desired margin m:

```math
n = \left\lceil \frac{z^2 \, p(1-p)}{m^2} \right\rceil
```

For ±5 points at p = 0.5 that is 385 — a sobering number when your golden set has 50 questions.

### 8. Many tests, some false alarms

Test 27 Brazilian states at α = 0.05 and you expect about one "significant" result by chance alone. The Bonferroni correction tests each at α / m. It is conservative but simple; at minimum, report how many comparisons you made.

### 9. Correlation, confounding and Simpson's paradox

A correlation (Pearson r between −1 and 1) measures linear association, not cause. A **confounder** affects both variables — distant states may have both longer deliveries and different review habits. **Simpson's paradox**: a trend that holds in every subgroup can reverse when groups are combined, because the group sizes differ. Before claiming a cause, ask what else differs between the groups, and look within segments.

## Exercises and checks

| ID | Task | Check |
|---|---|---|
| 01 | `describe_robust(x)`: mean, median, sample std, Q1, Q3, IQR | Matches NumPy on known data |
| 02 | `iqr_outliers(x, k)`: boolean mask outside Q1 − k·IQR, Q3 + k·IQR | Flags the planted extreme value only |
| 03 | `standard_error(x)` | `ValueError` for fewer than 2 values |
| 04 | `normal_ci(x, confidence)` for 90 / 95 / 99% | Wider for higher confidence; `ValueError` otherwise |
| 05 | `bootstrap_ci(x, stat, n_boot, confidence, seed)` | Reproducible with a seed; close to the normal CI for the mean; works for the median |
| 06 | `sampling_means(population, n, reps, seed)` | Their std ≈ population std / √n |
| 07 | `permutation_test(a, b, n_perm, seed)`: two-sided p-value | Small for clearly different groups, large for identical ones |
| 08 | `cohens_d(a, b)`: standardised mean difference | Sign follows `b − a`; known value on simple data |
| 09 | `paired_bootstrap_ci(a, b, n_boot, confidence, seed)`: CI of mean(b − a) | Excludes 0 for a consistent improvement; `ValueError` on length mismatch |
| 10 | `wilson_interval(successes, n, z)` | 45/50 → about (0.786, 0.957); stays within [0, 1] at 0/10 |
| 11 | `sample_size_for_proportion(p, margin, z)` | p = 0.5, ±0.05 → 385 |
| 12 | `pearson_r(x, y)` without `np.corrcoef` | Matches `np.corrcoef`; `ValueError` for a constant input |
| 13 | `bonferroni(p_values, alpha)` | Rejects only p < α / m |

*Explain* questions for notes.md: what does a 95% confidence interval mean, in one sentence a manager would understand? Why can a tiny p-value describe an unimportant difference? Why is a paired comparison better for comparing two RAG configurations on the same questions?

## Apply to Olist

Using your Day 11–12 functions (`add_delivery_columns`, `latest_review_per_order`):

1. Delivery days of delivered orders: `describe_robust`, outlier count, and 95% intervals for the mean (normal and bootstrap) and for the median (bootstrap). Which summary would you report, and why?
2. Review score, late vs on-time: difference in means with a bootstrap interval, permutation-test p-value (use a random subsample of ~5,000 orders per group if it is slow) and Cohen's d.
3. Late-delivery rate in the three smallest states by order count, with Wilson intervals. Compare with São Paulo.
4. Pearson r between delivery days and review score. Name one plausible confounder.

Record the printed numbers in notes.md, with the seed and sample sizes you used.

## Stretch

- Simulate Simpson's paradox: build two segments where option B beats A in each, but A wins overall, and explain why.
- If you have SciPy, compare your permutation p-value with `scipy.stats.ttest_ind(..., equal_var=False)` and your Wilson interval with `statsmodels`' `proportion_confint(method="wilson")`.

## Important pitfalls

- "Not significant" does not mean "no effect" — the interval may be wide because n is small.
- Deciding the test after looking at the data (or stopping an A/B test the moment p < 0.05) inflates false positives.
- Bootstrapping 50 eval questions cannot fix a biased question set; the interval only covers sampling noise.
- `np.std` defaults to `ddof=0` (population); pandas `.std()` defaults to `ddof=1` (sample).
- Averages of ratings (1–5 stars) hide the distribution; also report the share of 1-star reviews.

## Resources

| Type | Resource | What/why | Priority |
|---|---|---|---|
| Book | [OpenIntro Statistics](https://www.openintro.org/book/os/) (free PDF) | Sampling, inference, proportions — clear and applied | Core |
| Book | *Practical Statistics for Data Scientists* (Bruce, Bruce & Gedeck, 2nd ed.) | Bootstrap, permutation tests, A/B testing — chapters to verify | Core |
| Video | [StatQuest – Statistics Fundamentals](https://www.youtube.com/@statquest) | Short visual explanations of p-values, CIs, bootstrap | Core |
| Article | Evan Miller – *How Not To Run an A/B Test* | The peeking problem | Further |
| Book | *AI Engineering* (Chip Huyen), evaluation chapters | How these tools apply to LLM evaluation | Further |

## Done when

- [ ] All thirteen exercises attempted; `python exercises.py` reports 13 passed.
- [ ] Olist questions 1–4 answered with actual numbers, seeds and sample sizes in notes.md.
- [ ] *Explain* questions answered in plain language.
- [ ] One corrected mistake documented.
