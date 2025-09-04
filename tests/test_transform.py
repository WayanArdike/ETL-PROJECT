import unittest
import pandas as pd
from datetime import datetime
from utils.transform import transform_data


data = pd.DataFrame({
            'Title': ['Produk A'],
            'Price': ['<span class="price">$100.00</span>'],
            'Rating': ['Rating: ⭐ 4.5 / 5'],
            'Colors': ['3 Colors'],
            'Size': ['Size: M'],
            'Gender': ['Gender: Men'],
            'Timestamp': [datetime.now()]
        })

class TestTransformData(unittest.TestCase):

    def test_transform_data(self):
        df_result = transform_data(data)

        self.assertEqual(df_result.iloc[0]['Title'], 'Produk A')
        self.assertEqual(df_result.iloc[0]['Price'], 1600000) 
        self.assertEqual(df_result.iloc[0]['Rating'], 4.5)
        self.assertEqual(df_result.iloc[0]['Colors'], 3)
        self.assertEqual(df_result.iloc[0]['Size'], 'M')
        self.assertEqual(df_result.iloc[0]['Gender'], 'Men')

        self.assertEqual(df_result['Title'].dtype, 'object')
        self.assertEqual(df_result['Price'].dtype, 'float64')
        self.assertEqual(df_result['Rating'].dtype, 'float64')
        self.assertEqual(df_result['Colors'].dtype, 'Int64')
        self.assertEqual(df_result['Size'].dtype, 'object')
        self.assertEqual(df_result['Gender'].dtype, 'object')
        self.assertEqual(df_result['Timestamp'].dtype, 'datetime64[ns]')

if __name__ == '__main__':
    unittest.main()
