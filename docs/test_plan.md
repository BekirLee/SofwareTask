# C. Test Plan
**Levels:** unit/component tests and Flask+SQLite integration tests; manual system smoke test. **Tools:** unittest, Flask test client, SQLite. **Entry:** Python 3.10+, dependencies installed, app imports. **Exit:** all automated tests pass, no critical/high defects, Must requirements mapped, manual UI smoke test completed.

**Techniques:** equivalence partitioning (valid/invalid email; stock available/unavailable); boundary value analysis (zero copies; active-loan cap); state transition testing (active to returned); use-case testing (checkout/return).

| Test | Requirement | Input | Expected |
|---|---|---|---|
| T-01 | FR-01/03 | Add and search title | Record appears |
| T-02 | FR-05/07 | Checkout then return | Loan created; stock restored |
| T-03 | FR-06 | Checkout same single copy twice | Second checkout rejected |
| T-04 | FR-02 | Duplicate ISBN | Rejected |
| T-05 | FR-04 | Duplicate member email | Rejected |
| T-06 | FR-01 | Zero-copy book | Saved with zero available |
| T-07 | FR-08 | Sixth active loan | Rejected (not yet automated) |
| T-08 | FR-09 | Return twice | Second return rejected (not yet automated) |
| T-09 | FR-10/11 | Overdue loan/dashboard | Correct status/count (manual) |
