import pandas as pd
from utils.extract import extract_main
from utils.transform import transform_data
from utils.load import save_to_csv

def main():
    data = extract_main()
    transform = transform_data(data)
    csv = save_to_csv(transform)
    return csv

if __name__ == "__main__":
    main()
