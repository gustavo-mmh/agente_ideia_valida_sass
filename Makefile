# Nome do ambiente virtual
VENV = venv
PYTHON = $(VENV)/bin/python
PIP = $(VENV)/bin/pip

init:
	python3 -m venv $(VENV)

install:
	$(PIP) install -r requirements.txt

update:
	$(PIP) install --upgrade -r requirements.txt

run:
	FLASK_APP=app.py FLASK_ENV=development $(PYTHON) -m flask run

test:
	$(PYTHON) -m unittest discover -s tests

clean:
	rm -rf __pycache__ */__pycache__ .pytest_cache .coverage *.pyc *.pyo *.pyd
