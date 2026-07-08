print("Pipeline Started")

from src.load_data import load_data
from src.clean_data import clean_data
from src.feature_engineering import create_features
from src.export_data import export_data

# Load data
df = load_data("data/raw/FIFA-21 Complete.csv")

# Clean data
df = clean_data(df)

# Create features
df = create_features(df)

# Export processed data
export_data(df, "data/processed/fifa21_players_clean.csv")

print("Pipeline completed successfully!")