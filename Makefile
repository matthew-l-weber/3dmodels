.PHONY: help new scad cad verify render dimensions test sandbox-init

PYTHON ?= $(shell if [ -x /opt/cad-venv/bin/python ]; then echo /opt/cad-venv/bin/python; else echo python3; fi)
CAD ?= openscad

help:
	@echo "3D STL & Parametric CAD Workflow Targets:"
	@echo "  make new NAME=part-name [CAD=openscad|build123d]  Scaffold models/<part-name>/"
	@echo "  make scad FILE=path/to/design.scad                Compile .scad -> .stl, validate, render views"
	@echo "  make cad FILE=path/to/design.py                   Run Build123d script, validate, render views"
	@echo "  make verify STL=path/to/model.stl                 Run watertight/manifold/Ender3-v2 checks"
	@echo "  make render INPUT=path/to/model.stl|design.scad   Render 4-angle PNGs and contact sheet"
	@echo "  make dimensions MODEL=models/my-part              Render renders/dimensions.png (optional dimensions.json)"
	@echo "  make test                                         Run round-trip workflow tests"
	@echo "  make sandbox-init                                 Host-only: install ~/agent-stack proxy + state dirs (once)"

new:
	@test -n "$(NAME)" || (echo "Usage: make new NAME=part-name [CAD=build123d|openscad]" && exit 1)
	@$(PYTHON) scripts/scaffold_model.py "$(NAME)" --cad "$(CAD)"

scad:
	@test -n "$(FILE)" || (echo "Usage: make scad FILE=path/to/design.scad" && exit 1)
	@mkdir -p "$(dir $(FILE))build" "$(dir $(FILE))renders"
	@STL_OUT="$(dir $(FILE))build/$(basename $(notdir $(FILE))).stl"; \
	bash scripts/scad_build.sh "$(FILE)" "$$STL_OUT" --3mf; \
	$(PYTHON) scripts/stl_validate.py "$$STL_OUT"; \
	$(PYTHON) scripts/render_views.py "$$STL_OUT" --out-dir "$(dir $(FILE))renders"; \
	$(PYTHON) scripts/render_dimensions.py "$(dir $(FILE))"

cad:
	@test -n "$(FILE)" || (echo "Usage: make cad FILE=path/to/design.py" && exit 1)
	@$(PYTHON) "$(FILE)"
	@for stl in "$(dir $(FILE))"build/*.stl; do \
		[ -f "$$stl" ] || continue; \
		$(PYTHON) scripts/stl_validate.py "$$stl"; \
		$(PYTHON) scripts/render_views.py "$$stl" --out-dir "$(dir $(FILE))renders"; \
	done
	@$(PYTHON) scripts/render_dimensions.py "$(dir $(FILE))"

verify:
	@test -n "$(STL)" || (echo "Usage: make verify STL=path/to/model.stl" && exit 1)
	@$(PYTHON) scripts/stl_validate.py "$(STL)"

render:
	@test -n "$(INPUT)" || (echo "Usage: make render INPUT=path/to/model.stl|design.scad" && exit 1)
	@$(PYTHON) scripts/render_views.py "$(INPUT)"

dimensions:
	@test -n "$(MODEL)" || (echo "Usage: make dimensions MODEL=models/my-part" && exit 1)
	@$(PYTHON) scripts/render_dimensions.py "$(MODEL)"

test:
	@$(PYTHON) -m unittest discover -s tests -v

sandbox-init:
	@bash .devcontainer/host-init.sh
