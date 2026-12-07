import math


def fit_k(times, temps, t_env=20.0):
    """Return the cooling constant k (per second) fitted to the measurements."""
    t0 = temps[0]
    y = [math.log((temp - t_env) / (t0 - t_env)) for temp in temps]
    return -sum(t * yi for t, yi in zip(times, y)) / sum(t * t for t in times)
