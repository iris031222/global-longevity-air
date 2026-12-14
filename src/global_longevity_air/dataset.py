import pandas as pd
from pathlib import Path

def load_data():
    """
    Load the final merged dataset

    The Return Value:
    A Pandas DataFrame containing all the merged indicators

    Example:
    load_data()
    """
    file_path = Path(__file__).parent / 'data' / 'final_merge_data.csv'
    data = pd.read_csv(file_path)
    return data