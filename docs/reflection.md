# G. Reflection
The key challenge was turning a short idea into testable requirements. The brief suggests catalogue, members and loans but leaves loan duration, copy representation and fine policy open. I chose a 14-day loan and five active loans as explicit assumptions, rather than presenting them as universal library rules.

The implementation models a title with aggregate copy counts. This simplifies the system but cannot identify a particular damaged or missing physical copy. A future version should add an Item entity and barcode. The design separates Book, Member and Loan, while Flask route functions coordinate validation and persistence; this is a small-project simplification compared with a fully layered service architecture.

Checkout and return are the most important integrity workflows. Tests check that stock cannot be checked out when unavailable and that a return restores stock. More automated tests should be added for the active-loan boundary, repeated returns, overdue calculations and dashboard totals. A measured coverage report should be generated after local execution; coverage alone does not prove that requirements are satisfied.

If I repeated the work, I would interview a librarian earlier, validate the business rules, add individual copy records, implement authentication/CSRF protection, and maintain Git issues and commits throughout development.

## AI tool use
AI assistance was used to help structure requirements, suggest test cases and draft an initial code/documentation scaffold. The student must review, understand, run and adapt the work and follow the course academic-integrity rules.
