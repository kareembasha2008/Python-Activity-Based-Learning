# Case Study 08: Repeated Transaction Detection
**Reference:** Case Study 28 from College Circular (100 Case Studies)

## Problem Statement

Financial transaction processing systems face continuous exposure to payment replay errors, duplicate billing debits, and fraud attacks. A common indication of point-of-sale terminal malfunction or malicious replay attack is when the exact same account is debited for the identical monetary amount within a short time window (e.g. within 5 minutes).

Additionally, financial compliance rules mandate immediate surveillance of transactions exceeding high-value thresholds (e.g. >= Rs. 50,000) or high velocity bursts (e.g. more than 3 transactions on the same account within a 10-minute window). A fraud detection engine must audit transaction feeds and flag suspicious events with appropriate risk severity levels.
