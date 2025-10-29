"""
Data Loader utility for UTI diagnostic system
"""

import json
import os
from typing import Dict, Any, Optional


class DataLoader:
    """Utility class for loading medical data"""
    
    def __init__(self):
        """Initialize the data loader"""
        self.data_directory = os.path.join(os.path.dirname(__file__), '..', '..', 'data')
    
    def load_symptoms_data(self, file_path: Optional[str] = None) -> Dict[str, Any]:
        """
        Load symptoms data from file or return default data
        
        Args:
            file_path: Optional path to custom symptoms data file
            
        Returns:
            Dictionary with symptoms data
        """
        if file_path and os.path.exists(file_path):
            try:
                with open(file_path, 'r', encoding='utf-8') as f:
                    return json.load(f)
            except (json.JSONDecodeError, IOError) as e:
                print(f"Error loading symptoms data from {file_path}: {e}")
                print("Using default medical knowledge...")
        
        # Return empty dict to use default knowledge from MedicalKnowledge class
        return {}
    
    def save_symptoms_data(self, data: Dict[str, Any], file_path: str) -> bool:
        """
        Save symptoms data to file
        
        Args:
            data: Symptoms data to save
            file_path: Path where to save the data
            
        Returns:
            True if successful, False otherwise
        """
        try:
            # Create directory if it doesn't exist
            os.makedirs(os.path.dirname(file_path), exist_ok=True)
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, ensure_ascii=False, indent=2)
            
            print(f"Symptoms data saved to {file_path}")
            return True
            
        except (IOError, OSError) as e:
            print(f"Error saving symptoms data to {file_path}: {e}")
            return False
    
    def load_patient_data(self, file_path: str) -> Dict[str, Any]:
        """
        Load patient data from file
        
        Args:
            file_path: Path to patient data file
            
        Returns:
            Dictionary with patient data
        """
        if not os.path.exists(file_path):
            return {}
        
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError) as e:
            print(f"Error loading patient data from {file_path}: {e}")
            return {}
    
    def get_available_data_files(self) -> Dict[str, str]:
        """
        Get list of available data files in the data directory
        
        Returns:
            Dictionary mapping file names to full paths
        """
        if not os.path.exists(self.data_directory):
            return {}
        
        data_files = {}
        
        try:
            for filename in os.listdir(self.data_directory):
                if filename.endswith('.json'):
                    file_path = os.path.join(self.data_directory, filename)
                    data_files[filename] = file_path
        except OSError as e:
            print(f"Error accessing data directory {self.data_directory}: {e}")
        
        return data_files