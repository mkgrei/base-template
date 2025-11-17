.PHONY: help install install-dev test lint format check clean build docker-build docker-run

# Default target
help:
	@echo "Available targets:"
	@echo "  install      - Install production dependencies"
	@echo "  install-dev  - Install development dependencies"
	@echo "  test         - Run tests with coverage"
	@echo "  lint         - Run linting checks"
	@echo "  format       - Format code with ruff"
	@echo "  check        - Run linting and tests (pre-commit check)"
	@echo "  clean        - Remove build artifacts and cache files"
	@echo "  build        - Build Docker image"
	@echo "  docker-build - Build Docker image"
	@echo "  docker-run   - Run Docker container"

# Install production dependencies
install:
	uv pip install -e .

# Install development dependencies
install-dev:
	uv pip install -e ".[dev]"

# Run tests with coverage
test:
	pytest -v

# Run linting
lint:
	ruff check src tests

# Format code
format:
	ruff format src tests
	ruff check --fix src tests

# Pre-commit check: format, lint, and test
check: format lint test
	@echo "✓ All checks passed!"

# Clean build artifacts
clean:
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info
	rm -rf .pytest_cache
	rm -rf .coverage
	rm -rf htmlcov/
	find . -type d -name __pycache__ -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete

# Build Docker image
build: docker-build

docker-build:
	docker build -t llm-project-template:latest .

docker-run:
	docker run --rm -it llm-project-template:latest
