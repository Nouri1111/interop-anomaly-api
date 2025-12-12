install:
	python -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt
run:
	uvicorn app.main:app --reload
lint:
	ruff app
format:
	ruff app --fix
coverage:
	pytest --cov=app --cov-report=term-missing
