# Case Study 08: Repeated Transaction Detection - Assumptions and Constraints

## Assumptions & Operational Rules

- Timestamps are normalized as positive integers representing minutes from the start of the audit window.
- Amounts are non-negative numeric currency values.
- Duplicate transactions occur when Account and Amount match exactly within <= 5 minutes.
