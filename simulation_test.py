import random
import json
from pathlib import Path

N = 100_000
rng = random.Random(42)

weights = [1.5, 1.2, 1.0, 0.8, 0.5]
wins = [0] * len(weights)
top2 = [0] * len(weights)
top3 = [0] * len(weights)

for _ in range(N):
    order = sorted(
        range(len(weights)),
        key=lambda i: rng.expovariate(weights[i])
    )
    wins[order[0]] += 1

    for i in order[:2]:
        top2[i] += 1

    for i in order[:3]:
        top3[i] += 1

assert sum(wins) == N
assert sum(top2) == 2 * N
assert sum(top3) == 3 * N

result = {
    "synthetic_data": True,
    "trials": N,
    "horses": [
        {
            "horse": i + 1,
            "win_probability": wins[i] / N,
            "top2_probability": top2[i] / N,
            "top3_probability": top3[i] / N
        }
        for i in range(len(weights))
    ]
}

Path("output").mkdir(exist_ok=True)
Path("output/test_result.json").write_text(
    json.dumps(result, indent=2),
    encoding="utf-8"
)

print(json.dumps(result, indent=2))
print("100000 simulations completed.")
