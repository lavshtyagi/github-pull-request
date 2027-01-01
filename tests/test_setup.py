import os
import sys


def test_readme_exists():
    assert os.path.exists("README.md")


def test_python_version():
    assert sys.version_info >= (3, 14)
