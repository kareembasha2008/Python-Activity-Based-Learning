# Case Study 01: Progressive Electricity Billing - Structured Pseudocode

```text
BEGIN Progressive_Electricity_Billing
    CONSTANT FIXED_CHARGE = 75.00
    INPUT monthly_units_list
    
    FOR EACH month, units IN monthly_units_list DO:
        IF units <= 100 THEN
            energy_charge = units * 2.50
        ELSE IF units <= 200 THEN
            energy_charge = (100 * 2.50) + ((units - 100) * 3.75)
        ELSE IF units <= 400 THEN
            energy_charge = (100 * 2.50) + (100 * 3.75) + ((units - 200) * 5.20)
        ELSE
            energy_charge = (100 * 2.50) + (100 * 3.75) + (200 * 5.20) + ((units - 400) * 6.80)
        END IF
        
        IF units > 300 THEN
            surcharge = 0.05 * energy_charge
        ELSE
            surcharge = 0.0
        END IF
        
        gross_bill = energy_charge + FIXED_CHARGE + surcharge
        
        IF units <= 150 THEN
            rebate = 0.02 * gross_bill
        ELSE
            rebate = 0.0
        END IF
        
        net_payable = gross_bill - rebate
        
        IF previous_month_exists THEN
            pct_change = ((units - prev_units) / prev_units) * 100
            IF pct_change >= 25.0 THEN
                OUTPUT "Warning: Abnormal increase detected!"
            END IF
        END IF
        
        OUTPUT month, units, energy_charge, surcharge, rebate, net_payable
    END FOR
END
```
