.PHONY: figures fetch-charts
export PATTERN_ID

figures:
	mkdir -p figures

fetch-charts:
	python3 scripts/fetch_charts.py "$$PATTERN_ID"
