# Case Study 07: Student Timetable Conflict Detection - Test Cases & Verification Suite

| Test Case ID | Test Category | Input Data | Expected Output | Actual Output | Result |
|---|---|---|---|---|---|
| TC-07-A | Student Section Time Clash | CS101 (Monday Period 1-3) vs CS102 (Monday Period 2-4) both for Section CSE-A | Section clash detected between CS101 and CS102 for Section CSE-A during overlapping periods 2-3. | SECTION STUDENT CLASH | Monday (Period 1-3 vs 2-4) | Section CSE-A | CS101 & CS102 | **PASS** |
| TC-07-B | Room Double-Booking Clash | CS101 (Lab-1, Period 1-3) vs CS103 (Lab-1, Period 1-3) on Monday | Room double-booking clash detected for Lab-1 between CS101 and CS103. | ROOM DOUBLE-BOOKING | Monday (Period 1-3 vs 1-3) | Room Lab-1 | CS101 & CS103 | **PASS** |
| TC-07-C | Faculty Double-Booking Clash | Dr. S. Nair scheduled for CS105 (Tuesday Period 1-2) and CS106 (Tuesday Period 1-3) | Faculty time overlap detected for Dr. S. Nair during Tuesday period 1-2. | FACULTY TIME OVERLAP | Tuesday (Period 1-2 vs 1-3) | Prof. Dr. S. Nair | CS105 & CS106 | **PASS** |
