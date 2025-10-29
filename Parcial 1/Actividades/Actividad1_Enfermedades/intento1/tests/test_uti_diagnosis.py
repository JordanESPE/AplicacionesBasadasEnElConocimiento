"""
Unit tests for UTI diagnostic system
"""

import unittest
import sys
import os

# Add src to Python path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from models.symptom import Symptom
from models.diagnosis import Diagnosis
from models.search_tree import SearchTree, TreeNode
from algorithms.dfs_search import DFSSearch
from algorithms.bfs_search import BFSSearch
from utils.medical_knowledge import MedicalKnowledge


class TestSymptom(unittest.TestCase):
    """Test cases for Symptom class"""
    
    def test_symptom_creation(self):
        """Test symptom creation"""
        symptom = Symptom("Disuria", "high")
        self.assertEqual(symptom.name, "Disuria")
        self.assertEqual(symptom.severity, "high")
    
    def test_symptom_equality(self):
        """Test symptom equality"""
        symptom1 = Symptom("Disuria")
        symptom2 = Symptom("disuria")
        self.assertEqual(symptom1, symptom2)


class TestDiagnosis(unittest.TestCase):
    """Test cases for Diagnosis class"""
    
    def test_diagnosis_creation(self):
        """Test diagnosis creation"""
        diagnosis = Diagnosis("Cistitis aguda", 0.85)
        self.assertEqual(diagnosis.name, "Cistitis aguda")
        self.assertEqual(diagnosis.confidence, 0.85)
    
    def test_confidence_percentage(self):
        """Test confidence percentage calculation"""
        diagnosis = Diagnosis("Test", 0.75)
        self.assertEqual(diagnosis.get_confidence_percentage(), "75.0%")


class TestSearchTree(unittest.TestCase):
    """Test cases for SearchTree class"""
    
    def setUp(self):
        """Set up test tree"""
        self.tree = SearchTree()
        self.root = TreeNode("root", "Root Node")
        self.tree.set_root(self.root)
        
        # Add some children
        child1 = TreeNode("child1", "Child 1")
        child2 = TreeNode("child2", "Child 2")
        self.root.add_child(child1)
        self.root.add_child(child2)
    
    def test_tree_creation(self):
        """Test tree creation and basic properties"""
        self.assertIsNotNone(self.tree.root)
        self.assertEqual(self.tree.get_node_count(), 3)
        self.assertEqual(len(self.root.children), 2)
    
    def test_node_finding(self):
        """Test finding nodes"""
        node = self.tree.find_node("child1")
        self.assertIsNotNone(node)
        self.assertEqual(node.data, "Child 1")


class TestDFSSearch(unittest.TestCase):
    """Test cases for DFS search algorithm"""
    
    def setUp(self):
        """Set up test environment"""
        self.tree = SearchTree()
        self.dfs = DFSSearch()
        
        # Create test tree
        root = TreeNode("root", "Root")
        self.tree.set_root(root)
        
        symptom1 = TreeNode("symptom_fever", "Fever")
        symptom2 = TreeNode("symptom_pain", "Pain")
        root.add_child(symptom1)
        root.add_child(symptom2)
    
    def test_dfs_search(self):
        """Test DFS search functionality"""
        results = self.dfs.search(self.tree, ["symptom_fever"])
        
        self.assertEqual(results['algorithm'], 'DFS')
        self.assertEqual(results['targets_found'], 1)
        self.assertGreater(results['nodes_visited'], 0)


class TestBFSSearch(unittest.TestCase):
    """Test cases for BFS search algorithm"""
    
    def setUp(self):
        """Set up test environment"""
        self.tree = SearchTree()
        self.bfs = BFSSearch()
        
        # Create test tree
        root = TreeNode("root", "Root")
        self.tree.set_root(root)
        
        symptom1 = TreeNode("symptom_fever", "Fever")
        symptom2 = TreeNode("symptom_pain", "Pain")
        root.add_child(symptom1)
        root.add_child(symptom2)
    
    def test_bfs_search(self):
        """Test BFS search functionality"""
        results = self.bfs.search(self.tree, ["symptom_fever"])
        
        self.assertEqual(results['algorithm'], 'BFS')
        self.assertEqual(results['targets_found'], 1)
        self.assertGreater(results['nodes_visited'], 0)


class TestMedicalKnowledge(unittest.TestCase):
    """Test cases for Medical Knowledge base"""
    
    def setUp(self):
        """Set up test environment"""
        self.knowledge = MedicalKnowledge()
    
    def test_symptom_categories(self):
        """Test getting symptom categories"""
        categories = self.knowledge.get_symptom_categories()
        self.assertIsInstance(categories, dict)
        self.assertGreater(len(categories), 0)
    
    def test_symptom_lookup(self):
        """Test symptom lookup by name"""
        symptom_data = self.knowledge.get_symptom_by_name("Disuria")
        self.assertIsInstance(symptom_data, dict)
        self.assertIn('name', symptom_data)
    
    def test_diagnosis_calculation(self):
        """Test diagnosis calculation"""
        diagnoses = self.knowledge.get_possible_diagnoses(["Disuria", "Fiebre"])
        self.assertIsInstance(diagnoses, dict)


if __name__ == '__main__':
    unittest.main()