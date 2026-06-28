# TODO

## Budget snapshot + saved budget tables (MySQL)
- [ ] Create `backend/models/budget_snapshot.py`
- [ ] Create `backend/models/saved_budget.py`
- [ ] Update `backend/models/__init__.py` exports
- [ ] Update `backend/services/budget_service.py` to insert snapshot rows on recalculation
- [ ] Add Alembic migration creating MySQL tables
- [ ] Run migrations and smoke test insert/update

