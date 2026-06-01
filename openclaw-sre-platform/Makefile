.PHONY: up down test lint seed-load incident-latency incident-errors incident-dependency clean zip

up:
	docker compose up --build -d

down:
	docker compose down -v

test:
	cd apps/api && python -m pytest -q

lint:
	cd apps/api && python -m ruff check . || true

seed-load:
	python apps/load-generator/load.py --url http://localhost:8080 --seconds 60 --rps 5

incident-latency:
	curl -X POST http://localhost:8080/admin/failure-mode -H 'content-type: application/json' -d '{"latency_ms":850,"error_rate":0.02,"dependency_mode":"slow"}'
	python apps/load-generator/load.py --url http://localhost:8080 --seconds 120 --rps 10

incident-errors:
	curl -X POST http://localhost:8080/admin/failure-mode -H 'content-type: application/json' -d '{"latency_ms":80,"error_rate":0.25,"dependency_mode":"healthy"}'
	python apps/load-generator/load.py --url http://localhost:8080 --seconds 120 --rps 10

incident-dependency:
	curl -X POST http://localhost:8080/admin/failure-mode -H 'content-type: application/json' -d '{"latency_ms":100,"error_rate":0.05,"dependency_mode":"degraded"}'
	python apps/load-generator/load.py --url http://localhost:8080 --seconds 120 --rps 10

clean:
	find . -type d -name __pycache__ -prune -exec rm -rf {} +
	find . -type f -name '*.pyc' -delete

zip:
	cd .. && zip -r openclaw-sre-platform.zip openclaw-sre-platform -x '*/.git/*' '*/__pycache__/*'
