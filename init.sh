if [ ! -d "venv" ]; then
    python -m venv venv
fi
venv/bin/python -m pip install --upgrade pip
venv/bin/pip install texttest