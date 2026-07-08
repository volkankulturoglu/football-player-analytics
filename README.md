# Football Player Analytics Pipeline

A modular Python data pipeline for loading, cleaning, transforming, and exporting football player data.

This project was created to practice data engineering concepts such as ETL pipelines, feature engineering, and modular Python project structure.

---

## Project Structure

```
football-player-analytics/

├── data/
│   ├── raw/
│   └── processed/
│
├── notebooks/
│   └── exploration.ipynb
│
├── src/
│   ├── load_data.py
│   ├── clean_data.py
│   ├── feature_engineering.py
│   └── export_data.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

## Features

- Load raw football player data
- Basic data cleaning
- Feature engineering
- Export processed dataset
- Modular project structure

---

## Feature Engineering

The pipeline creates several new features:

- `potential_gap`
- `is_young_player`
- `is_elite_player`
- `primary_position`

---

## Technologies

- Python
- Pandas
- Jupyter Notebook
- Matplotlib

---

## How to Run

Clone the repository

```bash
git clone <repository_url>
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the pipeline

```bash
python main.py
```

The processed dataset will be exported to:

```
data/processed/
```

---

## Future Improvements

- SQLite database export
- Data validation
- Logging
- Unit testing
- Docker support
- Automated pipeline execution

---

## Author

Volkan K.