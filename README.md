# Contact Book OOP

A simple **Object-Oriented Python** project to manage a contact book with a clean CLI interface.  
Data is persisted in JSON format, and the project includes a full set of **unit tests** using `pytest`.

## Features

- Add, list, search, update, and delete contacts.
- JSON-based persistent storage.
- Clean CLI interface with user-friendly prompts.
- Unit and integration tests for core modules.

## Requirements

- Python 3.10+
- pipenv or venv for virtual environment management

## Installation

```bash
git clone https://github.com/TTanoz/contact-book-oop.git
cd contact-book-oop
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

## Running the Application

```bash
python main.py
```

## Running Tests

```bash
pytest -q
```

## Project Structure

```
contact-book-oop/
├─ data/               # JSON data storage
├─ models.py           # Contact and ContactBook classes
├─ storage.py          # JSON load/save utilities
├─ utils.py            # CLI utilities for parsing and safe input
├─ main.py             # CLI entry point
└─ tests/              # Unit and integration tests
```

## License

This project is licensed under the MIT License. See the LICENSE file for details.
