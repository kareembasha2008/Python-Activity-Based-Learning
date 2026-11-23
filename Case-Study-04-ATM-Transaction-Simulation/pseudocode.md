# Case Study 04: ATM Transaction Sequence Simulation - Structured Pseudocode

```text
BEGIN ATM_Transaction_Simulator
    MIN_BALANCE = 1000.0
    DAILY_LIMIT = 25000.0
    SINGLE_LIMIT = 10000.0
    
    balance = initial_balance
    daily_withdrawn = 0.0

    FOR EACH (txn_id, txn_type, amount) IN transaction_stream DO:
        IF amount <= 0 THEN
            LOG_REJECT(txn_id, "Negative or zero amount")
        ELSE IF txn_type == "DEPOSIT" THEN
            balance = balance + amount
            LOG_SUCCESS(txn_id, amount, balance)
        ELSE IF txn_type == "WITHDRAWAL" THEN
            IF amount MOD 100 != 0 THEN
                LOG_REJECT(txn_id, "Must be multiple of 100")
            ELSE IF amount > SINGLE_LIMIT THEN
                LOG_REJECT(txn_id, "Exceeds single txn limit")
            ELSE IF (daily_withdrawn + amount) > DAILY_LIMIT THEN
                LOG_REJECT(txn_id, "Exceeds daily withdrawal limit")
            ELSE IF (balance - amount) < MIN_BALANCE THEN
                LOG_REJECT(txn_id, "Minimum balance breach")
            ELSE
                balance = balance - amount
                daily_withdrawn = daily_withdrawn + amount
                LOG_SUCCESS(txn_id, amount, balance)
            END IF
        END IF
    END FOR
    OUTPUT audit_statement, final_balance
END
```
