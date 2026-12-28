# test_violetledger.py
"""
Tests for violet-ledger module.
"""

import unittest
from violetledger import violet-ledger

class Testviolet-ledger(unittest.TestCase):
    """Test cases for violet-ledger class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = violet-ledger()
        self.assertIsInstance(instance, violet-ledger)
        
    def test_run_method(self):
        """Test the run method."""
        instance = violet-ledger()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
