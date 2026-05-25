import subprocess

from counter import triangular


def test_triangular():
    assert triangular(16) == 136


def test_cli_output():
    output = subprocess.check_output(["python3", "counter.py"], text=True).strip()
    assert output == "parfit-counter=143"

