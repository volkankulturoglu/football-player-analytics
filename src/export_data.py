import pandas as pd

def export_data(df, output_path):
    """
    Export the processed DataFrame to a CSV file.
    """

    df.to_csv(output_path, index=False)

    print(f"Data successfully exported to: {output_path}")