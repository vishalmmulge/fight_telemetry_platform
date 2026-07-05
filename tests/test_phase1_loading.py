"""
Unit Tests: Data Loading (Phase 1)
Tests for dataset loading and inspection
"""

import pytest
import numpy as np
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).parent.parent / 'scripts'))
from phase1_dataset_loader import DatasetLoader

@pytest.mark.unit
@pytest.mark.data
class TestDatasetLoader:
    """Test dataset loading functionality"""
    
    def test_dataset_file_exists(self, project_paths):
        """Test that dataset file exists"""
        dataset_path = Path(r"C:\Users\visha\Desktop\LIFE\TELEMENTRY\DASHlink_full_fourclass_raw_comp.npz")
        assert dataset_path.exists(), "Dataset file not found"
    
    def test_dataset_summary_exists(self, project_paths):
        """Test that dataset summary was generated"""
        summary_path = project_paths['data'] / 'dataset_summary.json'
        assert summary_path.exists(), "Dataset summary not found"
    
    def test_dataset_summary_structure(self, project_paths):
        """Test dataset summary JSON structure"""
        summary_path = project_paths['data'] / 'dataset_summary.json'
        
        with open(summary_path) as f:
            summary = json.load(f)
        
        assert 'dataset_info' in summary
        assert 'arrays' in summary
        assert 'features' in summary
        assert 'statistics' in summary
    
    def test_dataset_statistics(self, project_paths):
        """Test dataset statistics are correct"""
        summary_path = project_paths['data'] / 'dataset_summary.json'
        
        with open(summary_path) as f:
            summary = json.load(f)
        
        stats = summary['statistics']
        assert stats['total_flights'] == 99837
        assert stats['total_timesteps'] == 160
        assert stats['total_features'] == 20
    
    def test_dataset_classes(self, project_paths):
        """Test that all 4 classes are present"""
        summary_path = project_paths['data'] / 'dataset_summary.json'
        
        with open(summary_path) as f:
            summary = json.load(f)
        
        features = summary['features']
        assert features['n_classes'] == 4
        assert features['classes'] == [0.0, 1.0, 2.0, 3.0]

@pytest.mark.unit
class TestSampleDataProcessing:
    """Test data processing with sample data"""
    
    def test_sample_data_shape(self, sample_flight_data):
        """Test sample data has correct shape"""
        data = sample_flight_data['data']
        assert data.shape == (100, 160, 20)
    
    def test_sample_labels_valid(self, sample_flight_data):
        """Test sample labels are valid"""
        labels = sample_flight_data['labels']
        assert len(labels) == 100
        assert all(label in [0, 1, 2, 3] for label in labels)
    
    def test_data_types(self, sample_flight_data):
        """Test data types are correct"""
        data = sample_flight_data['data']
        labels = sample_flight_data['labels']
        
        assert data.dtype in [np.float32, np.float64]
        assert labels.dtype in [np.int32, np.int64]
