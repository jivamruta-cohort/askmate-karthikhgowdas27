"""Measure how fast AskMate replies: 50 questions, then p50 and p95.  Type:  python speedtest.py"""

import os
import time

os.environ["ASKMATE_LLM"] = "fake"     # measure your code, not the AI's network
from answer import load_products, reply  # noqa: E402
from speed import percentile  # noqa: E402

QUESTIONS = ["Glory toilet", "18 by 14 basin", "pilar cock", "kitchen sink under 3000", "Do you sell paint?"] * 10
products = load_products()
times = []
for q in QUESTIONS:
    start = time.perf_counter()
    reply(q, products)
    times.append((time.perf_counter() - start) * 1000)
print(f"p50: {percentile(times, 50):.0f} ms   p95: {percentile(times, 95):.0f} ms   (of {len(times)} replies)")
print("Write both numbers in REPORT.md in the next task. A real AI adds about a second: run it on your live app too.")
