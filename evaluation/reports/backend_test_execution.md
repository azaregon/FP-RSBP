# Backend Test Execution Snapshot

**Execution date:** 2026-12-16

**Command:**

```powershell
Push-Location backend
python -m pytest -q
Pop-Location
```

**Result:** `16 passed in 141.33s`

**Dataset:** Canonical `v2/import/` (8 professions).

**Scope:** Complete `backend/tests/test_api.py` and `backend/tests/test_reasoning.py` suite.

**Test count:**

- API and integration tests: 9
- Hybrid reasoning and knowledge-base tests: 7
- Total: 16
