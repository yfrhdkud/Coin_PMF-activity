import scipy.stats as stats

x = 3

n = 10

prob1 = stats.binom.pmf(x,n, 0.5)
print(f"Probability of getting 3 heads is {prob1}")

prob2 = 1-stats.binom.pmf(0, n=10, p = .5,) - stats.binom.pmf(1, n=10, p = .5)- stats.binom.pmf(2, n=10, p= .5)

print(f"Probability of getting 2 heads is {prob2}")