# SQL injection via string formatting
# CWE-89 | Severity: CRITICAL
# File: test/test_query_plan_regression.py line 264

**Risk:** SQL query built by string formatting. Attacker can inject arbitrary SQL.

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
