.PHONY: typing

typing-no-docker:
	uv run mypy --strict -p typing_challenge

typing:
	docker build -t typing-challenge .
	docker run --rm -v $(PWD):/app typing-challenge