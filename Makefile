.PHONY: run test sample clean

run:
	python3 src/main.py

test:
	python3 -m unittest discover -s tests -v

sample:
	python3 src/main.py < samples/sample_input.txt

clean:
	find . -type d -name "_pycache_" -exec rm -rf {} +
