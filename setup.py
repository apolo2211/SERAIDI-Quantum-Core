# setup.py
from setuptools import setup, find_packages

setup(
    name="seraidi-quantum",
    version="1.0.0",
    packages=find_packages(),
    install_requires=[
        "flask",
        "flask-cors",
        "python-dotenv",
    ],
)