# Football Player Analytics | ETL Pipeline & SQL Analytics

A modular project that processes FIFA player data through an ETL pipeline and performs SQL-based exploratory analysis.

The project uses publicly available FIFA player data to demonstrate data engineering concepts including ETL pipelines, data cleaning, feature engineering, SQLite integration, and SQL analytics while following a modular Python project structure.

---

## Dataset

The project is based on publicly available FIFA player data containing attributes such as:

- Player Name
- Age
- Nationality
- Club
- Position
- Overall Rating
- Potential
- Market Value
- Wage
- Player Statistics

The dataset is used for educational purposes to practice data engineering and SQL analytics techniques.

---

## Project Structure

```text
football-player-analytics/

├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── exploration.ipynb
│
├── queries/
│   ├── *.sql
│
├── src/
│   ├── clean_data.py
│   ├── config.py
│   ├── export_data.py
│   ├── export_sqlite.py
│   ├── feature_engineering.py
│   ├── load_data.py
│   ├── logger.py
│   └── sql_queries.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Project Workflow

```text
Raw FIFA Player Data
        │
        ▼
   Data Loading
        │
        ▼
   Data Cleaning
        │
        ▼
Feature Engineering
        │
        ▼
 Export to SQLite
        │
        ▼
   SQL Analysis
```

---

## Features

- Modular ETL pipeline
- Configurable project structure
- Data cleaning and preprocessing
- Feature engineering
- Logging support
- Export processed data to CSV
- Export processed data to SQLite
- SQL-based exploratory analysis
- Organized SQL queries for reusability

---

## Feature Engineering

The pipeline creates several additional features, including:

- `potential_gap`
- `is_young_player`
- `is_elite_player`
- `primary_position`

---

## Current SQL Analysis

The project currently includes SQL analyses such as:

- Player ranking analysis
- Position-based statistics
- Age distribution analysis
- Team performance exploration

The SQL scripts are organized inside the `queries/` directory and executed against the SQLite database.

---

## Technologies

- Python
- Pandas
- SQLite
- SQL
- Jupyter Notebook
- Git
- GitHub

---

## How to Run

Clone the repository:

```bash
git clone https://github.com/volkankulturoglu/football-player-analytics.git
```

Navigate to the project directory:

```bash
cd football-player-analytics
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the pipeline:

```bash
python main.py
```

After execution:

- The cleaned dataset is exported to `data/processed/`
- A SQLite database is generated automatically
- SQL queries can be executed against the generated database

---

## Future Improvements and Roadmap

- [x] Modular ETL Pipeline
- [x] Data Cleaning & Preprocessing
- [x] Feature Engineering
- [x] CSV Export
- [x] SQLite Database Integration
- [x] Initial SQL Analysis
- [ ] Advanced SQL Analysis (CTEs & Window Functions)
- [ ] Additional SQL Business Questions
- [ ] Python Data Visualization
- [ ] Interactive Dashboard (Power BI or Streamlit)
- [ ] Query Performance Optimization
- [ ] Documentation for SQL Queries

---

