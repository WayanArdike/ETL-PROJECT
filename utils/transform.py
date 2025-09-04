import pandas as pd
import numpy as np

        
def transform_data(data ):

        try:
                df = data
        except Exception as e:
                print(f'Terjadi kesalahan saat memuat {e}')

        df[['Price','Rating', 'Colors', 'Size', 'Gender']] = df[['Price','Rating', 'Colors', 'Size', 'Gender']].astype('string')
        df['Title'] = df['Title'].astype('object')
        df['Timestamp'] = pd.to_datetime(df['Timestamp'])

        df['Price'] = df['Price'].str.replace(r'[^\d.]', '', regex=True)
        df['Price'] = df['Price'].replace('', np.nan).astype('float')
        df['Price'] = df['Price'] * 16000
        df['Rating'] = df['Rating'].str.extract(r'([\d.]+)\s*/\s*5')[0].astype('float')
        df['Colors'] = df['Colors'].str.replace(r'\s*Colors\s*', '', regex=True)
        df['Colors'] = pd.to_numeric(df['Colors'], errors='coerce').astype('Int64')
        df['Size'] = df['Size'].str.replace(r'\s*Size:\s*', '', regex=True).astype('object')
        df['Gender'] = df['Gender'].str.replace(r'\s*Gender:\s*', '', regex=True).astype('object')

        df = df.dropna()
        df.duplicated()

        print(df.head())
        print(df.info())
        return df
        


if __name__ == '__main__':
        transform_data()