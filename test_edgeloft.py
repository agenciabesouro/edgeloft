# test_edgeloft.py
"""
Tests for edgeloft module.
"""

import unittest
from edgeloft import edgeloft

class Testedgeloft(unittest.TestCase):
    """Test cases for edgeloft class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = edgeloft()
        self.assertIsInstance(instance, edgeloft)
        
    def test_run_method(self):
        """Test the run method."""
        instance = edgeloft()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
