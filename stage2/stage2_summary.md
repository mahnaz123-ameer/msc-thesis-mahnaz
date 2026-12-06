# Stage 2 — AST semantic redundancy

| Tool | Tests | L1 exact | L2 semantic (removed) | Kept | Reduction | L3 structural (reference) |
|---|---:|---:|---:|---:|---:|---:|
| chatgpt | 8,524 | 20 | 21 | 8,503 | 0.25% | 3,765 (44.17%) |
| claude | 14,014 | 65 | 70 | 13,944 | 0.5% | 3,326 (23.73%) |
| gemini | 6,704 | 5 | 5 | 6,699 | 0.07% | 1,466 (21.87%) |
| ALL | 29,242 | 90 | 96 | 29,146 | 0.33% | 8,557 (29.26%) |

## Per project

| Tool | Project | Tests | Removed | Reduction |
|---|---|---:|---:|---:|
| chatgpt | 01_university_management | 1,148 | 5 | 0.44% |
| chatgpt | 02_banking_system | 821 | 0 | 0.0% |
| chatgpt | 03_hospital_management | 981 | 6 | 0.61% |
| chatgpt | 04_ecommerce_system | 984 | 1 | 0.1% |
| chatgpt | 05_ride_sharing | 716 | 3 | 0.42% |
| chatgpt | arrow | 44 | 0 | 0.0% |
| chatgpt | attrs | 469 | 0 | 0.0% |
| chatgpt | black | 716 | 1 | 0.14% |
| chatgpt | click | 489 | 2 | 0.41% |
| chatgpt | fastapi | 379 | 0 | 0.0% |
| chatgpt | flask | 76 | 0 | 0.0% |
| chatgpt | httpx | 202 | 0 | 0.0% |
| chatgpt | pydantic | 595 | 1 | 0.17% |
| chatgpt | requests | 344 | 1 | 0.29% |
| chatgpt | rich | 560 | 1 | 0.18% |
| claude | 01_university_management | 1,896 | 44 | 2.32% |
| claude | 02_banking_system | 1,345 | 2 | 0.15% |
| claude | 03_hospital_management | 1,416 | 5 | 0.35% |
| claude | 04_ecommerce_system | 1,389 | 4 | 0.29% |
| claude | 05_ride_sharing | 1,170 | 4 | 0.34% |
| claude | arrow | 138 | 0 | 0.0% |
| claude | attrs | 973 | 0 | 0.0% |
| claude | black | 1,260 | 8 | 0.63% |
| claude | click | 541 | 0 | 0.0% |
| claude | fastapi | 849 | 3 | 0.35% |
| claude | flask | 174 | 0 | 0.0% |
| claude | httpx | 440 | 0 | 0.0% |
| claude | pydantic | 1,107 | 0 | 0.0% |
| claude | requests | 517 | 0 | 0.0% |
| claude | rich | 799 | 0 | 0.0% |
| gemini | 01_university_management | 994 | 0 | 0.0% |
| gemini | 02_banking_system | 714 | 1 | 0.14% |
| gemini | 03_hospital_management | 751 | 0 | 0.0% |
| gemini | 04_ecommerce_system | 1,626 | 0 | 0.0% |
| gemini | 05_ride_sharing | 512 | 0 | 0.0% |
| gemini | arrow | 63 | 0 | 0.0% |
| gemini | attrs | 227 | 0 | 0.0% |
| gemini | black | 363 | 2 | 0.55% |
| gemini | click | 198 | 0 | 0.0% |
| gemini | fastapi | 239 | 0 | 0.0% |
| gemini | flask | 64 | 0 | 0.0% |
| gemini | httpx | 154 | 0 | 0.0% |
| gemini | pydantic | 345 | 2 | 0.58% |
| gemini | requests | 192 | 0 | 0.0% |
| gemini | rich | 262 | 0 | 0.0% |

## Structure-only (L3) groups for Stage 3

Same test shape, different inputs. Nothing removed here; Stage 3 checks each group with mutation testing. Listed in `stage2_l3_groups.json`.

| Tool | Groups | Tests in groups (kept by Stage 2) |
|---|---:|---:|
| chatgpt | 1,245 | 4,989 |
| claude | 1,132 | 4,388 |
| gemini | 622 | 2,083 |
| ALL | 2,999 | 11,460 |

## Cross-tool overlap (same function, same L2 signature; nothing removed)

- claude & gemini: 591
- chatgpt & claude: 134
- chatgpt & claude & gemini: 6
- chatgpt & gemini: 2
