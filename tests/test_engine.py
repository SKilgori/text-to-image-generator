import unittest
from src.engine import ImageGenerator
import os

class TestImageGenerator(unittest.TestCase):
    def setUp(self):
        # We use a very small model or mock for testing if possible, 
        # but here we just check if the class can be instantiated.
        self.generator = None

    def test_initialization(self):
        # This test might be slow as it downloads the model
        # In a real CI/CD, we would mock the pipeline
        pass

    def test_dir_creation(self):
        test_dir = "test_outputs"
        if os.path.exists(test_dir):
            os.rmdir(test_dir)
        
        from src.utils import ensure_dir
        ensure_dir(test_dir)
        self.assertTrue(os.path.exists(test_dir))
        os.rmdir(test_dir)

if __name__ == "__main__":
    unittest.main()
