import unittest
from bs4 import BeautifulSoup
from datetime import datetime
from utils.extract import extract_fashion_data 

class TestScraper(unittest.TestCase):
    def test_extract_fashion_data(self):
        html = '''
        <div class="collection-card">
            <div style="position: relative;">
                <img src="https://picsum.photos/280/350?random=3" class="collection-image" alt="Hoodie 3">  
            </div>
            <div class="product-details">
                <h3 class="product-title">Hoodie 3</h3>
                <div class="price-container">
                    <span class="price">$496.88</span>
                </div>
                <p style="font-size: 14px; color: #777;">Rating: ⭐ 4.8 / 5</p>
                <p style="font-size: 14px; color: #777;">3 Colors</p>
                <p style="font-size: 14px; color: #777;">Size: L</p>
                <p style="font-size: 14px; color: #777;">Gender: Unisex</p>
            </div>
        </div>
        '''
        soup = BeautifulSoup(html, 'html.parser')
        product = soup.find('div', class_='collection-card')
        result = extract_fashion_data(product)

        self.assertEqual(result['Title'], 'Hoodie 3')
        self.assertEqual(result['Price'], '$496.88')
        self.assertEqual(result['Rating'], 'Rating: ⭐ 4.8 / 5')
        self.assertEqual(result['Colors'], '3 Colors')
        self.assertEqual(result['Size'], 'Size: L')
        self.assertEqual(result['Gender'], 'Gender: Unisex')
        self.assertIsInstance(result['Timestamp'], datetime)

if __name__ == '__main__':
    unittest.main()
