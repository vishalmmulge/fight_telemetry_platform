"""
Integration Tests: FastAPI Backend (Phase 9)
Tests for REST API endpoints
"""

import pytest
import requests
import time
from pathlib import Path

# Check if API is running
def is_api_running(url):
    """Check if API server is running"""
    try:
        response = requests.get(f"{url}/health", timeout=2)
        return response.status_code == 200
    except:
        return False

@pytest.mark.integration
@pytest.mark.api
class TestAPIEndpoints:
    """Test API endpoints (requires running server)"""
    
    @pytest.fixture(autouse=True)
    def check_api_server(self, api_base_url):
        """Check if API server is running"""
        if not is_api_running(api_base_url):
            pytest.skip("API server not running. Start with: python backend/api.py")
    
    def test_root_endpoint(self, api_base_url):
        """Test root endpoint"""
        response = requests.get(f"{api_base_url}/")
        
        assert response.status_code == 200
        data = response.json()
        assert 'message' in data
        assert 'endpoints' in data
    
    def test_health_endpoint(self, api_base_url):
        """Test health check endpoint"""
        response = requests.get(f"{api_base_url}/health")
        
        assert response.status_code == 200
        data = response.json()
        assert data['status'] == 'healthy'
        assert 'timestamp' in data
    
    def test_statistics_endpoint(self, api_base_url):
        """Test statistics endpoint"""
        response = requests.get(f"{api_base_url}/statistics")
        
        assert response.status_code == 200
        data = response.json()
        
        assert 'total_flights' in data
        assert 'nominal_flights' in data
        assert 'anomalous_flights' in data
        assert 'anomaly_rate' in data
        
        assert data['total_flights'] == 99837
    
    def test_flights_endpoint_default(self, api_base_url):
        """Test flights endpoint with default parameters"""
        response = requests.get(f"{api_base_url}/flights")
        
        assert response.status_code == 200
        data = response.json()
        
        assert isinstance(data, list)
        assert len(data) <= 100  # Default limit
    
    def test_flights_endpoint_pagination(self, api_base_url):
        """Test flights endpoint pagination"""
        # Get first page
        response1 = requests.get(f"{api_base_url}/flights?limit=10&offset=0")
        data1 = response1.json()
        
        # Get second page
        response2 = requests.get(f"{api_base_url}/flights?limit=10&offset=10")
        data2 = response2.json()
        
        assert len(data1) == 10
        assert len(data2) == 10
        
        # First flight should be different
        assert data1[0]['flight_id'] != data2[0]['flight_id']
    
    def test_flights_endpoint_filter_by_label(self, api_base_url):
        """Test filtering flights by label"""
        response = requests.get(f"{api_base_url}/flights?label=0&limit=10")
        
        assert response.status_code == 200
        data = response.json()
        
        # All flights should have label 0
        for flight in data:
            assert flight['label'] == 0
    
    def test_flight_by_id_endpoint(self, api_base_url):
        """Test getting specific flight by ID"""
        flight_id = 100
        response = requests.get(f"{api_base_url}/flights/{flight_id}")
        
        assert response.status_code == 200
        data = response.json()
        
        assert data['flight_id'] == flight_id
        assert 'label' in data
        assert 'parameters' in data
    
    def test_flight_by_id_not_found(self, api_base_url):
        """Test getting non-existent flight"""
        flight_id = 999999
        response = requests.get(f"{api_base_url}/flights/{flight_id}")
        
        assert response.status_code == 404
    
    def test_anomalies_endpoint(self, api_base_url):
        """Test anomalies endpoint"""
        response = requests.get(f"{api_base_url}/anomalies?limit=20")
        
        assert response.status_code == 200
        data = response.json()
        
        assert isinstance(data, list)
        assert len(data) <= 20
        
        # All should be anomalies (label != 0)
        for anomaly in data:
            assert anomaly['label'] != 0
            assert 'anomaly_type' in anomaly
            assert 'risk_level' in anomaly
    
    def test_predict_endpoint(self, api_base_url):
        """Test prediction endpoint"""
        # Create sample features (80 features)
        import numpy as np
        features = np.random.randn(80).tolist()
        
        response = requests.post(
            f"{api_base_url}/predict",
            json={"features": features}
        )
        
        assert response.status_code == 200
        data = response.json()
        
        assert 'prediction' in data
        assert 'anomaly_probability' in data
        assert data['prediction'] in [0, 1]
        assert 0 <= data['anomaly_probability'] <= 1
    
    def test_predict_endpoint_invalid_features(self, api_base_url):
        """Test prediction with wrong number of features"""
        features = [0.1, 0.2, 0.3]  # Only 3 features instead of 80
        
        response = requests.post(
            f"{api_base_url}/predict",
            json={"features": features}
        )
        
        assert response.status_code == 400
    
    def test_report_endpoint(self, api_base_url):
        """Test report download endpoint"""
        response = requests.get(f"{api_base_url}/report")
        
        # Should return HTML file
        assert response.status_code == 200
        assert 'text/html' in response.headers['content-type']

@pytest.mark.integration
@pytest.mark.api
class TestAPIPerformance:
    """Test API performance"""
    
    @pytest.fixture(autouse=True)
    def check_api_server(self, api_base_url):
        """Check if API server is running"""
        if not is_api_running(api_base_url):
            pytest.skip("API server not running")
    
    def test_health_response_time(self, api_base_url):
        """Test health endpoint response time"""
        start = time.time()
        response = requests.get(f"{api_base_url}/health")
        duration = time.time() - start
        
        assert response.status_code == 200
        assert duration < 1.0, f"Health check took {duration}s"
    
    def test_statistics_response_time(self, api_base_url):
        """Test statistics endpoint response time"""
        start = time.time()
        response = requests.get(f"{api_base_url}/statistics")
        duration = time.time() - start
        
        assert response.status_code == 200
        assert duration < 2.0, f"Statistics took {duration}s"
    
    def test_concurrent_requests(self, api_base_url):
        """Test handling concurrent requests"""
        import concurrent.futures
        
        def make_request():
            return requests.get(f"{api_base_url}/health")
        
        # Make 10 concurrent requests
        with concurrent.futures.ThreadPoolExecutor(max_workers=10) as executor:
            futures = [executor.submit(make_request) for _ in range(10)]
            results = [f.result() for f in futures]
        
        # All should succeed
        assert all(r.status_code == 200 for r in results)
