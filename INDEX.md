# Index
| Case | Claim | Log |
|---|---|---|
| obligations_sum | issued total | logs/run.log:2 |
| assets_listed | held assets | logs/run.log:3 |
| hotwallet_balance | hot wallet separate | logs/run.log:4 |
| frozen_excluded | frozen not available | logs/run.log:5 |
| currency_grouping | per currency | logs/run.log:6 |
| negative_obligation_rejected | invalid rejected | logs/run.log:7 |
ALL_CHECKS_PASSED logs/run.log:8 Rerun python3 check_gateway.py; sha256sum -c MANIFEST.sha256
