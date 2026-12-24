PYTHON ?= python3

.PHONY: demo test book covers clean

demo:
	$(PYTHON) demo/two_entities.py

test:
	$(PYTHON) -m pytest tests/ -q

covers:
	sh build/make_covers.sh

book: covers
	sh build/build.sh

clean:
	rm -f source/main.aux source/main.log source/main.out source/main.toc \
	      source/main.idx source/main.ilg source/main.ind source/_*.stdout \
	      source/cover_front.aux source/cover_front.log \
	      source/cover_back.aux source/cover_back.log
