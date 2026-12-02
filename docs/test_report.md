# C. Test Report
Automated suite contains six tests for catalogue/search, checkout/return stock integrity, unavailable stock, duplicate ISBN, duplicate email and zero-copy registration. Run `python -m unittest discover -s tests -v`; the generated execution transcript is `automated_test_execution.txt`.

Coverage percentage is not claimed because coverage instrumentation was not run. To measure: `pip install coverage && coverage run -m unittest discover -s tests && coverage report -m`. Coverage shows executed code, not correctness or completeness.

| Defect/risk | Severity | Detection | Fix |
|---|---|---|---|
| Duplicate ISBN | Medium | uniqueness test | UNIQUE constraint |
| Stock could become negative | High | unavailable-copy test | validate before checkout |
| Double return could inflate stock | High | code review | reject already-returned loan |
| Member loan limit exceeded | Medium | boundary analysis | count active loans before checkout |
