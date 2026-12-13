# Security audit: janbjorge/pgqueuer

Date: 2026-12-13 | Auditor: [mutsuumii](https://github.com/mutsuumii)

## Summary

Found 21 issue(s): 21 critical.

## Findings

### 1. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_schema_support.py` line 56

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"CREATE SCHEMA {schema()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 2. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_schema_support.py` line 57

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"SET search_path TO {schema()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 3. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_schema_support.py` line 193

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"CREATE SCHEMA {schema()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 4. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 71

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await driver.execute(f"ANALYZE {queue_table()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 5. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 90

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await driver.execute(f"TRUNCATE {queue_table()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 6. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 98

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await driver.execute(f"ANALYZE {queue_table()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 7. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 173

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"ANALYZE {queue_table()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 8. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 193

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"ANALYZE {queue_table()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 9. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 264

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"ANALYZE {queue_table()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 10. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 270

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"VACUUM {queue_table()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 11. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 305

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"ANALYZE {queue_table()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 12. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 378

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await driver.execute(f"ANALYZE {queue_table()};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 13. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 424

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"ANALYZE {stats_table};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 14. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_query_plan_regression.py` line 577

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"ANALYZE {log_table};")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 15. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_schema_id_widen.py` line 15

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await apgdriver.execute(f"SELECT setval('{table}_id_seq', {int4_max - 1});")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 16. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_durability.py` line 24

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await blocker.execute(f"LOCK TABLE {settings.queue_table} IN ACCESS EXCLUSIVE MODE")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 17. [CRITICAL] SQL injection via string formatting

**CWE-89** | `test/test_durability.py` line 47

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await blocker.execute(f"LOCK TABLE {log_table} IN ACCESS SHARE MODE")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 18. [CRITICAL] SQL injection via string formatting

**CWE-89** | `tools/dequeue_plan.py` line 95

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await conn.execute(f"SET plan_cache_mode = {mode}")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 19. [CRITICAL] SQL injection via string formatting

**CWE-89** | `tools/dequeue_plan.py` line 97

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await conn.execute(f"PREPARE {statement_name()} AS {sql}")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 20. [CRITICAL] SQL injection via string formatting

**CWE-89** | `tools/dequeue_plan.py` line 144

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await conn.execute(f"TRUNCATE {tables.queue_table}, {tables.queue_table_log}")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---

### 21. [CRITICAL] SQL injection via string formatting

**CWE-89** | `tools/dequeue_plan.py` line 157

SQL query built by string formatting. Attacker can inject arbitrary SQL.

```
await conn.execute(f"ANALYZE {tables.queue_table}")
```

**Fix:** Use parameterized queries: cursor.execute('SELECT * FROM t WHERE id=%s', (val,))
---
