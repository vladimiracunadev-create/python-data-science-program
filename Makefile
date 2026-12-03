setup:
	uv sync

notebook:
	uv run jupyter notebook

app:
	uv run python -m app.app

demo:
	uv run python examples/run_demo.py

validate:
	uv run python examples/validate_program.py

test:
	uv run pytest -q

docker-up:
	docker compose up --build

sources-verify:
	uv run python scripts/verify-sources

sources-refresh:
	uv run python scripts/refresh-sources --all
