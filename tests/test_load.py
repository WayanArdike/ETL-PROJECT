import unittest
import pandas as pd
import os
from utils.load import save_to_csv
from datetime import datetime

class TestSaveToCSV(unittest.TestCase):
    def test_save_to_csv_success(self):
        timestamp = datetime.now()
        
        df = pd.DataFrame({
            'Title': ['Produk A', 'Produk B'],
            'Price': [10000, 20000],
            'Colors' : [3, 5],
            'Size' : ['M', 'XL'],
            'Gender': ['Men', 'Men'],
            'Timestamp' : [timestamp, timestamp]
        })

        result = save_to_csv(df)
        self.assertTrue(os.path.exists('products.csv'))
        os.remove('products.csv')
        self.assertIsNotNone(result)

if __name__ == '__main__':
    unittest.main()
