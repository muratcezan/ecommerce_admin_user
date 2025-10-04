# admin_user

`admin_user` is a modular Python package designed to provide **admin user models and services** for e-commerce projects. It is built to integrate seamlessly with multiple Flask microservices and depends on the `shared_db` package for database connectivity and migrations.

## Features

- **Admin model** with UUID-based unique primary key.
- Unique validation for `username` and `email`.
- Secure password storage with `password_hash`.
- Automatic timestamps: `created_at` and `updated_at`.
- Integration with the `shared_db` package for a shared SQLAlchemy database.
- Supports database migrations via Flask-Migrate.
- Designed for modular use across multiple projects.

## Requirements

- Python >= 3.9
- Flask >= 2.3.0
- Flask-SQLAlchemy >= 3.1.1
- SQLAlchemy >= 2.0.20
- Flask-Migrate >= 4.0.5
- [shared_db](https://github.com/muratcezan/ecommerce_shared_db) (GitHub repository)

## Installation

Install `admin_user` in your project using pip in editable mode:

```bash
# Activate your virtual environment first
pip install -e .
```
