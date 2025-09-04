
def save_to_csv(df):
    try:
        df.to_csv('products.csv', index=False)
        return True
    except Exception as e:
        print(f'Gagal save file ke CSV : {e}')
        return None


