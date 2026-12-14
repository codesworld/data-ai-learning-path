"""Day 13 warm-up: watch the central limit theorem on skewed data. Run with `python 00-warmup.py`."""
import numpy as np

rng = np.random.default_rng(42)

# Simulated "delivery days": right-skewed, like Olist (most fast, a long slow tail).
population = rng.lognormal(mean=2.3, sigma=0.5, size=200_000)
print(f"population: mean {population.mean():.2f}, median {np.median(population):.2f}, std {population.std():.2f}")
print("mean > median: the long tail pulls the mean up\n")

for n in [5, 30, 200]:
    means = np.array([rng.choice(population, size=n).mean() for _ in range(5_000)])
    predicted_se = population.std() / np.sqrt(n)
    print(f"n={n:>3}: std of 5,000 sample means = {means.std():.3f}  vs  sigma/sqrt(n) = {predicted_se:.3f}")
    counts, edges = np.histogram(means, bins=12)
    for count, left in zip(counts, edges):
        print(f"   {left:6.2f} | {'#' * int(60 * count / counts.max())}")
    print()
print("As n grows the histogram narrows (smaller standard error) and looks more symmetric (CLT).")
