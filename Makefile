PY ?= python3

.PHONY: all install sizing cad sim relay test clean iter iters

all:            ## full loop: config -> outputs/
	$(PY) run_all.py

install:
	$(PY) -m pip install -r requirements.txt

sizing: ; $(PY) -m sizing.estimate
cad:    ; $(PY) -m cad.airframe
sim:    ; $(PY) -m sim.hover_pitch
relay:  ; $(PY) -m relay.link_budget

iter:           ## one design iteration: make iter CFG=designs/airfoil/airfoil_v001.yaml
	$(PY) -m workflow run $(CFG)

iters:          ## list iterations and their check status
	$(PY) -m workflow list

test:
	$(PY) -m pytest -q

clean:
	rm -rf outputs .pytest_cache
