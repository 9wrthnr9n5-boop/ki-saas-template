COMPOSE ?= docker compose
COMPOSE_FILE ?= infra/docker-compose.dev.yml
DC := $(COMPOSE) -f $(COMPOSE_FILE)

.PHONY: setup dev stop logs test lint build

setup:
	@test -f .env || cp .env.example .env
	$(DC) build

dev:
	$(DC) up --build

stop:
	$(DC) down

logs:
	$(DC) logs -f

test:
	$(DC) run --rm api pytest
	$(DC) run --rm worker python -m unittest discover -s tests

lint:
	$(DC) run --rm api python -m compileall app
	$(DC) run --rm worker python -m compileall app
	$(DC) run --rm web npm run lint

build:
	$(DC) build
	$(DC) run --rm web npm run build
