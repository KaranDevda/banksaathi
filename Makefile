PY=backend/.venv/bin/python
.PHONY: setup db dev test lint migrate ingest index inspect neighbours eval web
setup:
	python3 -m venv backend/.venv && backend/.venv/bin/pip install -U pip && backend/.venv/bin/pip install -e "backend[dev,ml]"
db:
	docker compose up -d db
migrate:
	cd backend && PYTHONPATH=. .venv/bin/python scripts/migrate.py
dev:
	cd backend && .venv/bin/uvicorn app.main:app --reload --port 8000
test:
	cd backend && .venv/bin/python -m pytest -q
lint:
	cd backend && .venv/bin/ruff check .
ingest:
	cd backend && .venv/bin/python -m app.ingest.run $(ARGS)
index:
	cd backend && .venv/bin/python -m app.index.indexer $(ARGS)
inspect:
	cd backend && .venv/bin/python -m app.index.inspect
neighbours:
	cd backend && .venv/bin/python -m app.index.inspect "$(Q)"
manual:
	cd backend && PYTHONPATH=. .venv/bin/python scripts/manual_test.py
eval:
	cd backend && PYTHONPATH=. .venv/bin/python ../eval/run_eval.py --config ../eval/configs/$(CFG).yaml --dataset ../eval/datasets/$(DS).jsonl
compare:
	$(PY) eval/compare_runs.py
web:
	cd frontend && npm install && npm run dev
