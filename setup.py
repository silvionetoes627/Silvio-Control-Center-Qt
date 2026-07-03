#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
setup.py — empacotamento do Silvio Control Center Qt para publicação no PyPI.

Publicar:
    python3 setup.py sdist bdist_wheel
    python3 -m twine upload dist/*
"""

import os
from setuptools import setup

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(BASE_DIR, "README.md"), "r", encoding="utf-8") as f:
    long_description = f.read()

setup(
    name="Silvio-Control-Center-Qt",
    version="1.0.0",
    description="Central de Controle do SilvioLinux — interface gráfica em PyQt5",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Sílvio Ramalho Neto da Silva",
    author_email="sn.silvioneto627@gmail.com",
    url="https://github.com/silvionetoes627/silvio-control-center-qt",
    license="MIT",
    # OBS: o script principal usa hífens no nome (silvio-control-center-qt.py),
    # por isso não pode ser importado como módulo Python (import não aceita
    # hífen). Por isso ele é instalado como "script" executável direto,
    # em vez de um entry_point baseado em console_scripts.
    scripts=["silvio-control-center-qt.py"],
    include_package_data=True,
    package_data={
        "": ["assets/icons/*.png", "screenshots/*.png"],
    },
    data_files=[
        ("bin", ["silvio-control-center-qt"]),
        ("share/applications", ["silvio-control-center-qt.desktop"]),
        ("share/icons/hicolor/256x256/apps", ["assets/icons/icon.png"]),
    ],
    install_requires=[
        "PyQt5>=5.15.0",
    ],
    classifiers=[
        "Development Status :: 5 - Production/Stable",
        "Environment :: X11 Applications :: Qt",
        "Intended Audience :: End Users/Desktop",
        "License :: OSI Approved :: MIT License",
        "Operating System :: POSIX :: Linux",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Desktop Environment",
        "Topic :: System :: Systems Administration",
    ],
    python_requires=">=3.8",
    keywords="silviolinux control-center pyqt5 linux settings gui",
)
