# SQL injection via string formatting
# CWE-89 | Severity: CRITICAL
# File: test/test_schema_id_widen.py line 15

**Risk:** SQL query built by string formatting. Attacker can inject arbitrary SQL.

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
