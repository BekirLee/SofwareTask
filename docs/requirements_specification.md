# A. Requirements Specification — Library Management System

## 1. Introduction
A community library needs a small digital system to replace paper records for its catalogue, members and circulation. The system is primarily operated by librarians.

## 2. Scope
**In scope:** book catalogue and search; member registration; copy availability; checkout and return; loan history and overdue indication. **Out of scope:** member login, reservations, renewals, fines/payments, notifications, barcode/RFID, multi-branch support and integrations.

## 3. Stakeholders
| Stakeholder | Interest |
|---|---|
| Librarian | Catalogue, members, checkout and returns |
| Member | Accurate loan records and privacy |
| Library manager | Inventory and circulation overview |
| Maintainer | Installation, backup and support |

## 4. Functional requirements (MoSCoW)
| ID | The system shall… | Priority | Acceptance criteria |
|---|---|---|---|
| FR-01 | allow a librarian to add a book with title, author, category, optional ISBN and copy count | Must | Valid fields and copies >=0 create a visible record |
| FR-02 | enforce unique ISBN when supplied | Must | Duplicate ISBN is rejected; original remains |
| FR-03 | search by title, author or ISBN | Must | Matching records appear; unmatched query gives no result |
| FR-04 | register a member with name and unique email | Must | Valid member is saved; duplicate email rejected |
| FR-05 | check out an available copy to a registered member | Must | Active loan is created with due date 14 days later |
| FR-06 | reject checkout when no copy is available | Must | No loan is created and stock is unchanged |
| FR-07 | decrement availability on checkout and increment on return | Must | One copy is subtracted/returned exactly once |
| FR-08 | limit a member to five active loans | Must | Sixth active checkout is rejected |
| FR-09 | record return date and reject duplicate returns | Must | First return changes state; repeat does not alter stock |
| FR-10 | show active, returned and overdue loans | Must | Unreturned past-due loan is shown overdue |
| FR-11 | show dashboard totals for books, members, active and overdue loans | Should | Displayed totals equal database counts |
| FR-12 | edit book metadata | Could | Updated metadata appears in catalogue |
| FR-13 | support reservations and renewals | Won't | Excluded from this release |

## 5. Non-functional requirements
| ID | Quality | Measurable requirement |
|---|---|---|
| NFR-01 | Performance | Search among 5,000 local records returns within 2 seconds in single-user normal use |
| NFR-02 | Usability | Staff checkout can be completed in at most four form actions from Loans page |
| NFR-03 | Integrity | Checkout/return updates loan and stock consistently; failed operation leaves no partial update |
| NFR-04 | Privacy | Member data is not exposed on public pages; prototype is staff-facing/local |
| NFR-05 | Reliability | Committed data persists across normal restarts |
| NFR-06 | Compatibility | Runs on Python 3.10+ and a modern desktop browser without external DB server |
| NFR-07 | Maintainability | Automated tests run with one documented command |

## 6. Business rules
BR-01 default loan period 14 days. BR-02 maximum five active loans per member. BR-03 checkout requires available copy. BR-04 active return restores one copy. BR-05 supplied ISBN and member email are unique. BR-06 overdue means unreturned and due date earlier than today.

## 7. Assumptions
A book record represents a title with aggregate copy counts, not individual barcoded copies. Only librarians operate the prototype. Fixed loan duration is used because the brief gives no duration. Fines are excluded because no rate/grace period is specified. Email is the member's unique identifier.

## 8. Constraints
Single branch; SQLite; no external identity, payment or mail services; not hardened for public deployment.

## 9. Open issues
Should loan duration vary by member/book? Should members reserve unavailable titles? What fine/grace policy applies? What retention policy applies to member history? Should children require guardian consent?

## 10. Existing systems analysis (appendix)
**Koha:** open-source integrated library system. Its separation of bibliographic catalogue, patrons, holdings and circulation informs this project's separate Book, Member and Loan concepts. This prototype aggregates copies rather than modelling each barcode.

**Evergreen:** open-source library automation system. Its circulation workflows highlight loan state, due dates, returns and inventory control; these informed the checkout/return rules. This project omits advanced consortium and branch functionality.

These are high-level desk-research summaries; add access dates and your own screenshots/notes if your instructor requires evidence of hands-on comparison.
