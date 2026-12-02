# D. Traceability Matrix
| Requirement | Use case | Design concept | Code | Test |
|---|---|---|---|---|
| FR-01 | UC-01 | Book / catalogue | add_book | T-01 |
| FR-02 | UC-01 | unique ISBN constraint | add_book + schema | T-04 |
| FR-03 | UC-01 | catalogue search | books | T-01 |
| FR-04 | UC-02 | Member | add_member | T-05 |
| FR-05 | UC-03 | Loan and checkout sequence | checkout | T-02 |
| FR-06 | UC-03 | availability invariant | checkout | T-03 |
| FR-07 | UC-03/04 | loan and stock transition | checkout/return_book | T-02 |
| FR-08 | UC-03 | active-loan business rule | checkout | Manual/extension |
| FR-09 | UC-04 | returned state | return_book | Manual/extension |
| FR-10 | UC-05 | overdue derivation | loans | Manual/extension |
| FR-11 | UC-05 | dashboard | home | Manual/extension |

All Must requirements have a use case, design concept and implementation mapping. Some acceptance criteria need additional automated tests; see test plan.
