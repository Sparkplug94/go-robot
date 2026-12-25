.PHONY: setup

setup:
	uv sync --locked --python 3.12
	uv run --no-sync python scripts/install_katago.py
