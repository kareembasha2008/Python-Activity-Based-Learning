# Case Study 01: Progressive Electricity Billing - Algorithm

## Step-by-Step Algorithm

1. Start the program and initialize tariff constants and month arrays.
2. Input monthly consumption units for each billing cycle.
3. Compute energy charges progressively across the four tariff slabs using conditional branching.
4. If units > 300, calculate surcharge = 0.05 * energy charges; otherwise surcharge = 0.
5. Compute gross total = energy charges + fixed charge (Rs. 75.00) + surcharge.
6. If units <= 150, calculate rebate = 0.02 * gross total; otherwise rebate = 0.
7. Compute net payable bill = gross total - rebate.
8. Compare consumption of current month with previous month and calculate percentage change.
9. If percentage increase >= 25%, flag an 'ANOMALY SURGE' alert.
10. Display itemized monthly bills, cumulative bill, average monthly units, and conclude.
