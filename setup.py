from setuptools import setup, find_packages
from pathlib import Path

this_directory = Path(__file__).parent
long_description = (this_directory / "README.md").read_text(encoding="utf-8")

setup(
    name="mauzlib",
    version="0.1.0",
    url="file:///D:/Mauz/Website/Mauz_ch.html",
    packages=find_packages(),
    install_requires=[
        "pygame",
        "bs4"
    ],
    author="Nils",
    author_email="fetelkernils@gmail.com",
    description="Diese Lib ist von Mauz",
    long_description=long_description,
    long_description_content_type="text/markdown",
    include_package_data=True,   # wichtig, damit zusätzliche Dateien mitkommen
    package_data={
        "": ["LICENSE.md"],          # LICENSE ins Paket aufnehmen
        "": ["README.md"]
    },
    license="Mauz",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.12',
)
