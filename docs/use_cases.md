# B. Use case descriptions

## UC-01 Maintain catalogue
Actor: Librarian. Preconditions: Books page available. Main flow: enter title/author/category/ISBN/copies; submit; system validates and stores; catalogue displays record. Alternatives: missing required field, negative copies or duplicate ISBN produces error. Postcondition: valid book exists and available count equals total count.

## UC-02 Register member
Actor: Librarian. Preconditions: Members page available. Main flow: enter name/email; submit; system validates and saves. Alternatives: malformed or duplicate email is rejected. Postcondition: one member record exists for that email.

## UC-03 Checkout book
Actor: Librarian. Preconditions: book and member exist, stock available, member has fewer than five active loans. Main flow: select book/member; submit; system validates; creates loan due in 14 days and decrements stock. Alternatives: unknown record, no stock or limit reached; reject without stock change. Postcondition: active loan exists and availability reduced by one.

## UC-04 Return book
Actor: Librarian. Preconditions: active loan exists. Main flow: select Return; system records date and restores one copy. Alternatives: missing/already returned loan gives error without stock change. Postcondition: loan returned.

## UC-05 Review circulation
Actor: Librarian/Manager. Preconditions: app contains data. Main flow: open dashboard/loans; system displays totals and loan state. Alternative: empty records show empty state. Postcondition: circulation is reviewable.
