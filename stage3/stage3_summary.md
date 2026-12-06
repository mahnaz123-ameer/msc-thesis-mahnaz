# Stage 3 — Mutation validation of structure-only (L3) near-duplicates

Mutants: first-order AST mutants of the function under test, at most 200 per function. A group member is pruned only if every mutant it kills is also killed by the members that are kept.

| Tool | Tests | L3 groups | All needed | Partly prunable | Collapse to one | Inconclusive | Removed S2 | Removed S3 | Kept | Total reduction | Mutation score before → after |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| chatgpt | 8,524 | 1,245 | 58 | 385 | 677 | 125 | 21 | 2,820 | 5,683 | 33.33% | 49.09% → 49.09% |
| claude | 14,014 | 1,132 | 335 | 323 | 451 | 23 | 70 | 2,022 | 11,922 | 14.93% | 93.18% → 93.11% |
| gemini | 6,704 | 622 | 227 | 153 | 223 | 19 | 5 | 736 | 5,963 | 11.05% | 92.76% → 92.73% |
| ALL | 29,242 | 2,999 | 620 | 861 | 1,351 | 167 | 96 | 5,578 | 23,568 | 19.4% | 74.81% → 74.78% |

## Verdicts

- all_needed: 620
- collapse_to_one: 1,351
- inconclusive_module_did_not_run: 2
- inconclusive_no_kills: 114
- inconclusive_no_mutants: 2
- inconclusive_too_few_passing: 49
- partially_prunable: 861

## Mutants by operator

| Operator | Meaning | Mutants |
|---|---|---:|
| AOR | arithmetic operator replacement (+ <-> -, * <-> /, // -> /, % -> *, ** -> *, & <-> |) | 1,322 |
| ASR | augmented assignment replacement (+= -> -=, ...), same table as AOR | 259 |
| ROR | relational operator replacement: each of < <= > >= == != by each of the other five; in <-> not in, is <-> is not | 10,688 |
| LCR | logical connector replacement (and <-> or) | 679 |
| UOD | unary operator deletion (not x -> x, -x -> x) | 499 |
| COI | condition negation (if c -> if not c, while, ternary) | 2,860 |
| CRP | constant replacement: n -> n+1 and n -> n-1, True <-> False, 's' -> 'XXsXX' (also in default argument values) | 14,437 |
| RVR | return value replacement (return x -> return None) | 3,472 |
| BCR | break <-> continue | 79 |

## Verification

Not run (--no-verify or --no-write).

## Per project

| Tool | Project | Groups | Removed S3 | Total reduction | Score before → after |
|---|---|---:|---:|---:|---|
| chatgpt | 01_university_management | 193 | 446 | 39.29% | 59.15% → 59.15% |
| chatgpt | 02_banking_system | 140 | 334 | 40.68% | 48.76% → 48.76% |
| chatgpt | 03_hospital_management | 167 | 378 | 39.14% | 50.15% → 50.15% |
| chatgpt | 04_ecommerce_system | 156 | 380 | 38.72% | 38.28% → 38.28% |
| chatgpt | 05_ride_sharing | 129 | 277 | 39.11% | 45.17% → 45.17% |
| chatgpt | arrow | 6 | 13 | 29.55% | 68.04% → 68.04% |
| chatgpt | attrs | 40 | 57 | 12.15% | 68.35% → 68.35% |
| chatgpt | black | 93 | 225 | 31.56% | 56.86% → 56.86% |
| chatgpt | click | 59 | 133 | 27.61% | 47.3% → 47.3% |
| chatgpt | fastapi | 48 | 111 | 29.29% | 30.08% → 30.08% |
| chatgpt | flask | 5 | 42 | 55.26% | 27.43% → 27.43% |
| chatgpt | httpx | 27 | 96 | 47.52% | 41.72% → 41.72% |
| chatgpt | pydantic | 68 | 105 | 17.82% | 34.01% → 34.01% |
| chatgpt | requests | 44 | 95 | 27.91% | 65.65% → 65.65% |
| chatgpt | rich | 70 | 128 | 23.04% | 56.67% → 56.67% |
| claude | 01_university_management | 184 | 262 | 16.14% | 98.0% → 98.0% |
| claude | 02_banking_system | 174 | 157 | 11.82% | 96.72% → 96.72% |
| claude | 03_hospital_management | 137 | 164 | 11.94% | 96.2% → 96.2% |
| claude | 04_ecommerce_system | 139 | 158 | 11.66% | 95.59% → 95.13% |
| claude | 05_ride_sharing | 123 | 133 | 11.71% | 97.11% → 97.11% |
| claude | arrow | 15 | 27 | 19.57% | 93.88% → 93.88% |
| claude | attrs | 27 | 42 | 4.32% | 86.03% → 86.03% |
| claude | black | 104 | 382 | 30.95% | 88.78% → 88.78% |
| claude | click | 39 | 86 | 15.9% | 82.97% → 82.97% |
| claude | fastapi | 23 | 64 | 7.89% | 88.98% → 88.98% |
| claude | flask | 6 | 29 | 16.67% | 51.67% → 51.67% |
| claude | httpx | 25 | 149 | 33.86% | 74.82% → 74.82% |
| claude | pydantic | 30 | 104 | 9.39% | 88.89% → 88.89% |
| claude | requests | 42 | 119 | 23.02% | 93.57% → 93.57% |
| claude | rich | 64 | 146 | 18.27% | 81.27% → 81.14% |
| gemini | 01_university_management | 110 | 93 | 9.36% | 94.59% → 94.59% |
| gemini | 02_banking_system | 99 | 62 | 8.82% | 94.08% → 94.08% |
| gemini | 03_hospital_management | 70 | 60 | 7.99% | 95.39% → 95.39% |
| gemini | 04_ecommerce_system | 146 | 152 | 9.35% | 95.84% → 95.66% |
| gemini | 05_ride_sharing | 64 | 68 | 13.28% | 94.75% → 94.75% |
| gemini | arrow | 7 | 11 | 17.46% | 91.75% → 91.75% |
| gemini | attrs | 8 | 16 | 7.05% | 93.55% → 93.55% |
| gemini | black | 41 | 62 | 17.63% | 71.92% → 71.92% |
| gemini | click | 10 | 21 | 10.61% | 80.0% → 80.0% |
| gemini | fastapi | 12 | 17 | 7.11% | 93.94% → 93.94% |
| gemini | flask | 4 | 11 | 17.19% | 88.24% → 88.24% |
| gemini | httpx | 16 | 55 | 35.71% | 90.45% → 90.45% |
| gemini | pydantic | 11 | 74 | 22.03% | 95.31% → 95.31% |
| gemini | requests | 14 | 23 | 11.98% | 87.44% → 87.44% |
| gemini | rich | 10 | 11 | 4.2% | 82.95% → 82.95% |
