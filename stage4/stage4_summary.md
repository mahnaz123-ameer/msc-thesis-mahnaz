# Stage 4 — Coverage gaps of the pruned test suite

Each module of stage3/pruned_tests/ run alone under pytest-cov (branch coverage). Numbers are over the bodies of the functions under test (stage1/dataset.json). *Suite* = covered by any test of the tool; *own* = covered by the function's own test module.

| Tool | Functions | Line cov. (suite) | Branch cov. (suite) | Line cov. (own) | Branch cov. (own) | Fully covered | Partly | Not covered | Missed lines | Missed branches |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| ChatGPT | 924 | 81.53% | 73.98% | 79.45% | 71.76% | 540 | 364 | 12 | 1,118 | 852 |
| Claude | 924 | 96.93% | 95.6% | 96.83% | 95.45% | 856 | 58 | 2 | 186 | 144 |
| Gemini | 924 | 94.91% | 92.58% | 94.82% | 92.29% | 846 | 67 | 3 | 308 | 243 |
| Any tool (union) | 924 | 98.25% | 97.22% | – | – | 878 | 38 | 0 | 106 | 91 |

## Per project (suite coverage, lines / branches)

| Project | ChatGPT | Claude | Gemini | Any tool (union) |
|---|---:|---:|---:|---:|
| 01_university_management | 89.1% / 83.16% | 99.65% / 99.47% | 99.83% / 99.73% | 99.83% / 99.73% |
| 02_banking_system | 87.36% / 79.94% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| 03_hospital_management | 85.31% / 79.01% | 99.56% / 99.62% | 100.0% / 100.0% | 100.0% / 100.0% |
| 04_ecommerce_system | 87.13% / 79.33% | 100.0% / 100.0% | 100.0% / 99.67% | 100.0% / 100.0% |
| 05_ride_sharing | 90.81% / 84.8% | 100.0% / 100.0% | 98.95% / 99.02% | 100.0% / 100.0% |
| arrow | 90.62% / 88.89% | 100.0% / 100.0% | 100.0% / 100.0% | 100.0% / 100.0% |
| attrs | 93.89% / 94.89% | 99.68% / 98.86% | 95.82% / 93.18% | 99.68% / 98.86% |
| black | 84.67% / 81.03% | 96.74% / 97.24% | 95.43% / 92.76% | 99.51% / 100.0% |
| click | 75.07% / 70.88% | 94.05% / 91.21% | 88.39% / 84.62% | 95.47% / 93.96% |
| fastapi | 55.31% / 40.57% | 96.37% / 93.44% | 86.31% / 82.79% | 97.21% / 94.67% |
| flask | 67.02% / 46.15% | 78.72% / 69.23% | 98.94% / 94.23% | 98.94% / 96.15% |
| httpx | 67.92% / 59.38% | 98.11% / 95.83% | 90.57% / 85.42% | 98.87% / 96.88% |
| pydantic | 66.83% / 52.6% | 92.16% / 87.57% | 88.4% / 82.08% | 93.46% / 89.31% |
| requests | 92.33% / 87.5% | 91.99% / 90.28% | 95.12% / 93.75% | 99.3% / 98.61% |
| rich | 82.72% / 76.1% | 95.22% / 91.91% | 90.59% / 82.35% | 95.52% / 92.65% |

## Test module runs

- ChatGPT: 924 modules, status {'ok': 918, 'skipped': 6}, tests {'passed': 5379, 'failed': 299, 'skipped': 6}
- Claude: 924 modules, status {'ok': 923, 'skipped': 1}, tests {'passed': 11810, 'failed': 99, 'skipped': 26}
- Gemini: 924 modules, status {'ok': 921, 'collect_error': 3}, tests {'passed': 5706, 'failed': 243, 'error': 3, 'collect_error': 3, 'skipped': 4}
