import math


def temperature(t, k, t0, t_env=20.0):
    """Newton's law of cooling: temperature (deg C) at time t (s)."""
    return t_env + (t0 - t_env) * math.exp(-k * t)
