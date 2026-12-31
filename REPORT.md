# Gateway Balances Audit
Primary source: XRPL gateway_balances https://xrpl.org/docs/references/http-websocket-apis/public-api-methods/account-methods/gateway_balances . It reports obligations (amounts issued), assets (amounts held via trust lines), balances for hot wallets, frozen_balances.
Synthetic model checks obligations sum, assets, hotwallet, frozen exclusion from available, currency grouping, negative rejection. Full SHA-256 log.
Rerun: python3 check_gateway.py
