import sqlite3
from pathlib import Path

import pandas as pd


def load_query(file_name):
    query_path = Path("queries") / file_name

    with open(query_path, "r", encoding="utf-8") as file:
        return file.read()


def run_sql_queries(database_path):
    connection = sqlite3.connect(database_path)

    queries = {
        "top_overall_players": load_query("top_overall_players.sql"),
        "average_overall_by_position": load_query("average_overall_by_position.sql"),
        "young_high_potential_players": load_query("young_high_potential_players.sql"),
        "average_overall_by_team": load_query("average_overall_by_team.sql"),
    }

    results = {}

    for query_name, query in queries.items():
        results[query_name] = pd.read_sql_query(query, connection)

    connection.close()

    return results