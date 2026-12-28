# test_embercartography.py
"""
Tests for ember-cartography module.
"""

import unittest
from embercartography import ember-cartography

class Testember-cartography(unittest.TestCase):
    """Test cases for ember-cartography class."""
    
    def test_initialization(self):
        """Test class initialization."""
        instance = ember-cartography()
        self.assertIsInstance(instance, ember-cartography)
        
    def test_run_method(self):
        """Test the run method."""
        instance = ember-cartography()
        self.assertTrue(instance.run())

if __name__ == "__main__":
    unittest.main()
