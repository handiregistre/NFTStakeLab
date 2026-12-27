# test_nftstakelab.py
"""
Tests for NFTStakeLab module.
"""

import unittest
from nftstakelab import NFTStakeLab

class TestNFTStakeLab(unittest.TestCase):
    """Test cases for NFTStakeLab class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = NFTStakeLab()
        self.assertIsInstance(instance, NFTStakeLab)
        
    def test_run_method(self):
        """Test the run method."""
        instance = NFTStakeLab()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
