"""Setup module for the admin_user package.

This module provides the configuration for packaging the admin_user library,
which contains admin user models and services for ecommerce projects.
It is designed to be modular and easily integrated with multiple Flask microservices.
"""

import os
from setuptools import setup, find_packages


def read_long_description():
    """Reads the README.md file if it exists, otherwise returns an empty string.

    Returns:
        str: The content of README.md or empty string.
    """
    readme_path = os.path.join(os.path.dirname(__file__), "README.md")
    if os.path.exists(readme_path):
        with open(readme_path, "r", encoding="utf-8") as f:
            return f.read()
    return ""


setup(
    name="admin_user",  # <-- Burada değiştir
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "Flask>=2.3.0",            
        "Flask-SQLAlchemy>=3.1.1",
        "SQLAlchemy>=2.0.20",
        "Flask-Migrate>=4.0.5",
        "shared_db @ git+ssh://git@github.com/muratcezan/ecommerce_shared_db.git@main#egg=main"
    ],
    python_requires=">=3.9",
    author="Murat CEZAN",
    author_email="muratcezan@gmail.com",
    description="Shared SQLAlchemy database and migration layer for Flask microservices.",
    long_description=read_long_description(),
    long_description_content_type="text/markdown",
    license="MIT",
    url="https://github.com/muratcezan/ecommerce_shared_db",
    classifiers=[
        "Programming Language :: Python :: 3",
        "Framework :: Flask",
        "Operating System :: OS Independent",
        "License :: OSI Approved :: MIT License",
    ],
)