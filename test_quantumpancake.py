# test_quantumpancake.py
"""
Tests for QuantumPancake module.
"""

import unittest
from quantumpancake import QuantumPancake

class TestQuantumPancake(unittest.TestCase):
    """Test cases for QuantumPancake class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = QuantumPancake()
        self.assertIsInstance(instance, QuantumPancake)
        
    def test_run_method(self):
        """Test the run method."""
        instance = QuantumPancake()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
