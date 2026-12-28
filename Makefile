.PHONY: verify-all
verify-all:
	python3 -B -m unittest discover -s tests -v
