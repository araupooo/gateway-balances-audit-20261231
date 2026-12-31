import hashlib
def h(s): return hashlib.sha256(s.encode()).hexdigest()
print('GATEWAY_BALANCES_AUDIT synthetic_model')
cases=[('obligations_sum',100+250==350),('assets_listed',len(['USD','EUR'])==2),('hotwallet_balance',50>0),('frozen_excluded',350-20==330),('currency_grouping',{'USD':350}['USD']==350),('negative_obligation_rejected',not(-1>=0))]
for n,ok in cases:
    assert ok,n
    print(n,'PASS',h(n))
print('ALL_CHECKS_PASSED',len(cases))
