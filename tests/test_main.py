import unittest
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from main import MainApp

class TestMainApp(unittest.TestCase):
    def test_init(self):
        app = MainApp()
        self.assertIsNotNone(app)
    
    def test_async(self):
        app = MainApp()
        import asyncio
        result = asyncio.run(app.complex_async_operation([1, 2, 3]))
        self.assertEqual(result['count'], 3)

if __name__ == '__main__':
    unittest.main()
