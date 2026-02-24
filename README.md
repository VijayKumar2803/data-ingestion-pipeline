# Employee Data Ingestion Framework (HR Automation System)

A modular, configurable data ingestion pipeline built in Python for validating, cleaning, and storing employee records from multiple data sources.

---

## 📌 Problem Statement

Organizations frequently receive employee data from multiple sources such as:

- Branch offices
- Recruitment agencies
- Third-party HR vendors
- External APIs

These datasets often contain:

- Missing required fields
- Invalid email formats
- Negative or malformed salaries
- Duplicate employee IDs
- Schema inconsistencies

Processing such unvalidated data can lead to:

- Payroll failures
- Reporting inaccuracies
- Data corruption
- System crashes

This project solves that problem by implementing a structured, extensible data ingestion pipeline with validation, logging, and clean/invalid record segregation.

---

## 🧠 Architecture Overview

The system follows a layered, modular architecture:

Data Source → Reader → Validator → Cleaner → Storage → Output


### Key Design Principles

- Separation of concerns
- Extensible reader and storage layers
- Config-driven execution (YAML)
- Custom exception handling
- Structured logging
- Generator-based streaming

The system is designed to easily support:

- CSV ingestion
- API ingestion
- Multiple storage backends (file, DB, etc.)

---

## 🗂 Project Structure

```
project/
│
├── config/
│   └── config.yaml
│
├── data/
│   └── employees.csv
│
├── ingestion/
│   ├── base_reader.py
│   ├── csv_reader.py
│   └── api_reader.py
│
├── validation/
│   ├── schema_validator.py
│   └── data_cleaner.py
│
├── storage/
│   ├── base_storage.py
│   └── file_storage.py
│
├── utils/
│   ├── decorators.py
│   ├── exceptions.py
│   └── logger.py
│
├── output/
│   └── cleaned.csv
│
└── main.py
```


### Module Responsibilities

- **ingestion/** → Handles data extraction
- **validation/** → Validates schema and cleans records
- **storage/** → Stores processed data
- **utils/** → Cross-cutting concerns (logging, exceptions)
- **config/** → Runtime configuration

---

## ⚙️ How to Run

### 1️⃣ Clone Repository

```bash
git clone https://github.com/yourusername/data-ingestion-pipeline.git
cd data-ingestion-pipeline
```
### 2️⃣ Create Virtual Environment
```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

### 3️⃣ Install Dependencies
```bash
pip install -r requirements.txt
```
### 4️⃣ Run Application
```bash
python main.py
```
### 📊 Sample Output

Example logs:
```bash
WARNING - Invalid record skipped: Missing field: email
WARNING - Invalid record skipped: Salary must be greater than 0
WARNING - Invalid record skipped: Duplicate ID detected
INFO - Processing Complete | Total: 30, Valid: 17, Invalid: 13
```
### Cleaned Output

Valid records are written to:
```bash
output/cleaned.csv
```

Invalid records are logged with error reasons.

## 🚀 Features

- CSV ingestion  
- API-ready ingestion layer  
- Schema validation  
- Data cleaning  
- Deduplication logic  
- Config-driven execution  
- Structured logging  
- Modular storage layer  

---

## 🔮 Future Improvements

- SQLite / PostgreSQL storage backend  
- Dead-letter queue for invalid records  
- Batch processing for large datasets  
- REST API wrapper (FastAPI)  
- Docker support  
- Unit & integration tests  
- Performance benchmarking  
- Parallel processing  

---

## 🏗 Technical Highlights

- Abstract base classes for extensibility  
- Generator-based streaming  
- Custom exception hierarchy  
- Clean architecture principles  
- Configurable via YAML  
