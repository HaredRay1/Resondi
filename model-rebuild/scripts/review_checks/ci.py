from scipy.stats import beta, norm
def pc(k, n, method="wilson", a=0.05):
    if method == "beta":
        lo = beta.ppf(a/2, k, n-k+1) if k > 0 else 0.0
        hi = beta.ppf(1-a/2, k+1, n-k) if k < n else 1.0
        return lo, hi
    z = norm.ppf(1-a/2); p = k/n
    c = (p + z*z/(2*n)) / (1 + z*z/n); h = z*((p*(1-p)/n + z*z/(4*n*n))**0.5) / (1 + z*z/n)
    return c-h, c+h
