# F. Process Evidence
| Issue | Work item | Priority | State |
|---|---|---|---|
| LMS-01 | Requirements and scope | High | Done |
| LMS-02 | UML/ER design | High | Done |
| LMS-03 | Catalogue and members | High | Done |
| LMS-04 | Checkout and return | High | Done |
| LMS-05 | Automated tests | High | Done |
| LMS-06 | Local UI verification and Git history | High | Student action |

Suggested genuine Git workflow:
```bash
git init
git add docs README.md requirements.txt && git commit -m 'docs: specify library system'
git switch -c feature/catalogue-members
git add src && git commit -m 'feat: add catalogue and members'
git switch -c feature/circulation
git add src tests && git commit -m 'feat: implement circulation and tests'
```
These are instructions, not commits already made. Create your own repository history and push it.
