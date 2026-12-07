import csv
from pathlib import Path

from coolfit.fit import fit_k

with open("data/sample.csv") as f:
    rows = [(float(r["time_min"]), float(r["temperature_C"])) for r in csv.DictReader(f)]

times = [t for t, _ in rows]
temps = [temp for _, temp in rows]
k = fit_k(times, temps)

Path("results").mkdir(exist_ok=True)
with open("results/fit.csv", "w") as f:
    f.write(f"k_per_second\n{k}\n")

print(f"k = {k:.6f} per second")
