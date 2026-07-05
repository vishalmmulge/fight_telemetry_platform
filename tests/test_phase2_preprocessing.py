"""
Unit Tests: Data Preprocessing (Phase 2)
Tests for data preprocessing pipeline
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path

@pytest.mark.unit
@pytest.mark.data
class TestPreprocessedData:
    """Test preprocessed data files"""
    
    def test_parquet_file_exists(self, project_paths):
        """Test that processed parquet file exists"""
        parquet_path = project_paths['processed'] / 'processed_flight_data.parquet'
        assert parquet_path.exists(), "Processed parquet file not found"
    
    def test_csv_file_exists(self, project_paths):
        """Test that processed CSV file exists"""
        csv_path = project_paths['processed'] / 'processed_flight_data.csv'
        assert csv_path.exists(), "Processed CSV file not found"
    
    def test_quality_metrics_exists(self, project_paths):
        """Test that quality metrics file exists"""
        metrics_path = project_paths['processed'] / 'data_quality_metrics.json'
        assert metrics_path.exists(), "Quality metrics file not found"
    
    def test_parquet_data_shape(self, project_paths):
        """Test processed data has correct shape"""
        parquet_path = project_paths['processed'] / 'processed_flight_data.parquet'
        df = pd.read_parquet(parquet_path)
        
        assert len(df) == 99837, f"Expected 99837 records, got {len(df)}"
        assert len(df.columns) == 82, f"Expected 82 columns, got {len(df.columns)}"
    
    def test_required_columns_exist(self, project_paths):
        """Test that required columns exist"""
        parquet_path = project_paths['processed'] / 'processed_flight_data.parquet'
        df = pd.read_parquet(parquet_path)
        
        assert 'flight_id' in df.columns
        assert 'label' in df.columns
        assert 'p0_mean' in df.columns
        assert 'p0_std' in df.columns
    
    def test_no_missing_values(self, project_paths):
        """Test that there are no missing values"""
        parquet_path = project_paths['processed'] / 'processed_flight_data.parquet'
        df = pd.read_parquet(parquet_path)
        
        missing = df.isnull().sum().sum()
        assert missing == 0, f"Found {missing} missing values"
    
    def test_no_duplicates(self, project_paths):
        """Test that there are no duplicate rows"""
        parquet_path = project_paths['processed'] / 'processed_flight_data.parquet'
        df = pd.read_parquet(parquet_path)
        
        duplicates = df.duplicated().sum()
        assert duplicates == 0, f"Found {duplicates} duplicate rows"
    
    def test_label_distribution(self, project_paths):
        """Test label distribution is reasonable"""
        parquet_path = project_paths['processed'] / 'processed_flight_data.parquet'
        df = pd.read_parquet(parquet_path)
        
        label_counts = df['label'].value_counts()
        
        # Class 0 should be majority (nominal flights)
        assert label_counts[0] > label_counts[1]
        assert label_counts[0] > label_counts[2]
        assert label_counts[0] > label_counts[3]
    
    def test_normalized_features(self, project_paths):
        """Test that features are normalized"""
        parquet_path = project_paths['processed'] / 'processed_flight_data.parquet'
        df = pd.read_parquet(parquet_path)
        
        # Check that numeric features are roughly normalized (mean ~0, std ~1)
        feature_cols = [col for col in df.columns if col not in ['flight_id', 'label']]
        
        for col in feature_cols[:5]:  # Check first 5 features
            mean = df[col].mean()
            std = df[col].std()
            
            assert -0.5 < mean < 0.5, f"{col} mean {mean} not normalized"
            assert 0.5 < std < 1.5, f"{col} std {std} not normalized"

@pytest.mark.unit
class TestSampleDataProcessing:
    """Test processing with sample data"""
    
    def test_sample_dataframe_processing(self, sample_processed_data):
        """Test sample dataframe structure"""
        df = sample_processed_data
        
        assert 'flight_id' in df.columns
        assert 'label' in df.columns
        assert len(df) == 100
    
    def test_feature_extraction(self, sample_flight_data):
        """Test feature extraction from time series"""
        data = sample_flight_data['data'][0]  # First flight
        
        # Extract basic statistics
        mean_vals = np.mean(data, axis=0)
        std_vals = np.std(data, axis=0)
        
        assert len(mean_vals) == 20  # 20 parameters
        assert len(std_vals) == 20
        assert all(np.isfinite(mean_vals))
        assert all(np.isfinite(std_vals))
