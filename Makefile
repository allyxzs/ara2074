.PHONY: build test demo grafico serve assets check clean
build:
	python3 -m compileall -q src
test:
	python3 -m unittest discover -s tests -v
demo:
	./bin/ara2074 demo
grafico:
	./bin/ara2074 grafico assets/grafico.svg
serve:
	./bin/ara2074 serve
assets:
	python3 tools/make_assets.py
check: test
	./bin/ara2074 grafico /tmp/ara2074-grafico-check.svg
	diff assets/grafico.svg /tmp/ara2074-grafico-check.svg
	./bin/ara2074 demo > /dev/null
	./bin/ara2074 plan exemplo/plano.json > /dev/null
	./bin/ara2074 --version
clean:
	find . -name __pycache__ -type d -prune -exec rm -rf {} +
