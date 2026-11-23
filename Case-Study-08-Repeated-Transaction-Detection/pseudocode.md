# Case Study 08: Repeated Transaction Detection - Structured Pseudocode

```text
BEGIN Repeated_Transaction_Detector
    HIGH_VALUE_LIMIT = 50000.0
    DUPLICATE_TIME_WINDOW = 5
    BURST_TIME_WINDOW = 10
    
    INPUT transaction_stream (txn_id, account, amount, time_min, channel)
    suspicious_list = []

    FOR EACH t1 IN transaction_stream DO:
        is_suspicious = FALSE
        reasons = []
        severity = "NORMAL"

        IF t1.amount >= HIGH_VALUE_LIMIT THEN
            is_suspicious = TRUE
            reasons.APPEND("High-Value Exceeds Limit")
            severity = "HIGH"
        END IF

        FOR EACH t2 IN transaction_stream (WHERE t2 != t1) DO:
            IF t1.account == t2.account AND t1.amount == t2.amount THEN
                IF ABS(t1.time_min - t2.time_min) <= DUPLICATE_TIME_WINDOW THEN
                    is_suspicious = TRUE
                    reasons.APPEND("Duplicate Replay with " + t2.txn_id)
                END IF
            END IF
        END FOR

        burst_count = COUNT_TRANSACTIONS(t1.account, window=BURST_TIME_WINDOW)
        IF burst_count > 3 THEN
            is_suspicious = TRUE
            reasons.APPEND("Velocity Anomaly Burst")
            severity = "CRITICAL"
        END IF

        IF is_suspicious THEN
            suspicious_list.APPEND(t1, reasons, severity)
        END IF
    END FOR
    OUTPUT suspicious_list
END
```
