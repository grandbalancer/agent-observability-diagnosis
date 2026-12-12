"""Оценка порогов реплея при независимых исходах и общем исходном прогоне."""
import argparse
import csv
from math import comb
import random
import sys


def tail(n, minimum, p):
    return sum(comb(n, i) * p**i * (1 - p)**(n - i) for i in range(minimum, n + 1))


def estimate(n, failures, remaining, q, q_fixed, candidates, trials, rng):
    base = tail(n, failures, q)
    null = tail(n, n - remaining, 1 - q)
    useful = tail(n, n - remaining, 1 - q_fixed)
    admitted = first = power = any_prefix = confirmed_root = 0

    def series(p):
        return sum(rng.random() < p for _ in range(n))

    for _ in range(trials):
        if series(q) < failures:
            continue
        admitted += 1
        power += series(q_fixed) <= remaining
        # Корень один. Добавляем ровно одну подстановку, пока комбинация не сработает.
        for size in range(1, candidates + 1):
            if series(q) <= remaining:
                first += size == 1
                any_prefix += 1
                # Удаляем корень из первой успешной комбинации. Дальше цикл не идёт.
                confirmed_root += size == 1 or series(q) >= failures
                break
    prefix = 1 - (1 - null)**candidates
    root = null + (prefix - null) * base
    return (base * null, first / trials, base * useful, power / trials,
            base * prefix, any_prefix / trials, useful, power / admitted if admitted else None,
            base * root, confirmed_root / trials)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--trials", type=int, default=50000)
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--candidates", type=int, default=3)
    parser.add_argument("--residual", type=float, default=0.2,
                        help="доля исходной вероятности сбоя после полезной подстановки")
    args = parser.parse_args()
    if min(args.candidates, args.trials) < 1 or not 0 <= args.residual <= 1:
        parser.error("Нужны положительные trials и candidates, residual от 0 до 1.")
    rng = random.Random(args.seed)
    writer = csv.writer(sys.stdout, lineterminator="\n")
    writer.writerow(("rule", "q", "q_fixed", "candidates", "false_exact", "false_mc",
                     "power_exact", "power_mc", "any_false_exact", "any_false_mc",
                     "conditional_power_exact", "conditional_power_mc", "root_false_exact", "root_false_mc"))
    for n, failures, remaining in ((5, 4, 1), (3, 3, 0), (7, 6, 1), (8, 7, 1)):
        for i in range(1, 20):
            q = i / 20
            q_fixed = q * args.residual
            estimates = estimate(n, failures, remaining, q, q_fixed, args.candidates, args.trials, rng)
            writer.writerow((f"{n}/{failures}/{remaining}", q, round(q_fixed, 6), args.candidates,
                             *(f"{p:.6f}" if p is not None else "" for p in estimates)))


if __name__ == "__main__":
    main()
