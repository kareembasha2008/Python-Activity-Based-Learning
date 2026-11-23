# Case Study 04: ATM Transaction Sequence Simulation
**Reference:** Case Study 13 from College Circular (100 Case Studies)

## Problem Statement

Automated Teller Machines (ATMs) operate as critical transactional endpoints in retail banking, requiring strict adherence to security protocols, currency denomination rules, and regulatory limits. An ATM terminal must process an arbitrary sequence of credit (deposit) and debit (withdrawal) operations while protecting against overdraft violations, preserving required minimum balances, and enforcing per-transaction and daily cumulative caps.

A software simulation must process transactions sequentially, maintain a live ledger of available funds, validate cash dispensing denominations (multiples of Rs. 100), reject unauthorized operations with clear audit reasons, and output an immutable passbook statement.
