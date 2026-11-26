PY ?= python3

.PHONY: all install sizing cad sim relay test clean

all:            ## full loop: config -> outputs/
	$(PY) run_all.py

install:
	$(PY) -m pip install -r requirements.txt

sizing: ; $(PY) -m sizing.estimate
cad:    ; $(PY) -m cad.airframe
sim:    ; $(PY) -m sim.hover_pitch
relay:  ; $(PY) -m relay.link_budget

test:
	$(PY) -m pytest -q

clean:
	rm -rf outputs .pytest_cache
