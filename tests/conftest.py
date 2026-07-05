"""
Test Configuration and Fixtures
Shared fixtures for all tests
"""

import pytest
import pandas as pd
import numpy as np
from pathlib import Path
import sys

# Add project root to path
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

@pytest.fixture(scope="session")
def project_paths():
    """Project directory paths"""
    root = Path(__file__).parent.parent
    return {
        'root': root,
        'data': root / 'data',
        'processed': root / 'data' / 'processed',
        'database': root / 'database',
        'models': root / 'models',
        'reports': root / 'reports',
        'scripts': root / 'scripts'
    }

@pytest.fixture(scope="session")
def sample_flight_data():
    """Generate sample flight data for testing"""
    np.random.seed(42)
    n_flights = 100
    n_timesteps = 160
    n_params = 20
    
    data = np.random.randn(n_flights, n_timesteps, n_params)
    labels = np.random.choice([0, 1, 2, 3], size=n_flights, p=[0.9, 0.05, 0.03, 0.02])
    
    return {'data': data, 'labels': labels}

@pytest.fixture(scope="session")
def sample_processed_data():
    """Generate sample processed dataframe"""
    np.random.seed(42)
    n_records = 100
    
    data = {
        'flight_id': range(n_records),
        'label': np.random.choice([0, 1, 2, 3], size=n_records),
    }
    
    # Add parameter features
    for i in range(5):
        data[f'p{i}_mean'] = np.random.randn(n_records)
        data[f'p{i}_std'] = np.abs(np.random.randn(n_records))
        data[f'p{i}_min'] = np.random.randn(n_records) - 1
        data[f'p{i}_max'] = np.random.randn(n_records) + 1
    
    return pd.DataFrame(data)

@pytest.fixture(scope="session")
def api_base_url():
    """API base URL"""
    return "http://127.0.0.1:8000"

@pytest.fixture(scope="session")
def dashboard_url():
    """Dashboard URL"""
    return "http://127.0.0.1:8050"

@pytest.fixture
def temp_output_dir(tmp_path):
    """Temporary output directory"""
    return tmp_path

@pytest.fixture(scope="session")
def ml_test_features():
    """Sample ML features for testing"""
    np.random.seed(42)
    return np.random.randn(10, 80)  # 10 samples, 80 features

@pytest.fixture(scope="session")
def ml_test_labels():
    """Sample ML labels for testing"""
    np.random.seed(42)
    return np.random.choice([0, 1], size=10)
