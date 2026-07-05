"""
Unit Tests: Reports and Analytics
Tests for report generation and analytics
"""

import pytest
import json
from pathlib import Path
from bs4 import BeautifulSoup

@pytest.mark.unit
class TestReports:
    """Test generated reports"""
    
    def test_html_report_exists(self, project_paths):
        """Test HTML report file exists"""
        report_path = project_paths['reports'] / 'Mission_Analysis_Report.html'
        assert report_path.exists(), "HTML report not found"
    
    def test_csv_summary_exists(self, project_paths):
        """Test CSV summary exists"""
        csv_path = project_paths['reports'] / 'Flight_Summary.csv'
        assert csv_path.exists(), "CSV summary not found"
    
    def test_ml_results_csv_exists(self, project_paths):
        """Test ML results CSV exists"""
        csv_path = project_paths['reports'] / 'ML_Model_Results.csv'
        assert csv_path.exists(), "ML results CSV not found"
    
    def test_analytics_metrics_exists(self, project_paths):
        """Test analytics metrics JSON exists"""
        metrics_path = project_paths['reports'] / 'analytics_metrics.json'
        assert metrics_path.exists(), "Analytics metrics not found"
    
    def test_html_report_structure(self, project_paths):
        """Test HTML report structure"""
        report_path = project_paths['reports'] / 'Mission_Analysis_Report.html'
        
        with open(report_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        soup = BeautifulSoup(html_content, 'html.parser')
        
        # Check for key elements
        assert soup.find('html') is not None
        assert soup.find('head') is not None
        assert soup.find('body') is not None
        
        # Check for content
        assert 'Aircraft Flight Telemetry' in html_content
        assert 'Executive Summary' in html_content
        assert 'Mission Statistics' in html_content
        assert 'Machine Learning' in html_content
    
    def test_html_report_has_tables(self, project_paths):
        """Test HTML report contains tables"""
        report_path = project_paths['reports'] / 'Mission_Analysis_Report.html'
        
        with open(report_path, 'r', encoding='utf-8') as f:
            html_content = f.read()
        
        soup = BeautifulSoup(html_content, 'html.parser')
        tables = soup.find_all('table')
        
        assert len(tables) >= 2, "Report should have at least 2 tables"
    
    def test_csv_summary_structure(self, project_paths):
        """Test CSV summary structure"""
        import pandas as pd
        
        csv_path = project_paths['reports'] / 'Flight_Summary.csv'
        df = pd.read_csv(csv_path)
        
        assert 'Metric' in df.columns
        assert 'Value' in df.columns
        assert len(df) > 0

@pytest.mark.unit
class TestAnalytics:
    """Test analytics calculations"""
    
    def test_analytics_metrics_structure(self, project_paths):
        """Test analytics metrics JSON structure"""
        metrics_path = project_paths['reports'] / 'analytics_metrics.json'
        
        with open(metrics_path) as f:
            metrics = json.load(f)
        
        assert 'total_flights' in metrics
        assert 'nominal_flights' in metrics
        assert 'anomalous_flights' in metrics
        assert 'anomaly_rate' in metrics
    
    def test_analytics_calculations(self, project_paths):
        """Test analytics calculations are correct"""
        metrics_path = project_paths['reports'] / 'analytics_metrics.json'
        
        with open(metrics_path) as f:
            metrics = json.load(f)
        
        total = metrics['total_flights']
        nominal = metrics['nominal_flights']
        anomalous = metrics['anomalous_flights']
        
        # Check totals add up
        assert total == nominal + anomalous
        
        # Check anomaly rate
        expected_rate = round((anomalous / total) * 100, 2)
        assert abs(metrics['anomaly_rate'] - expected_rate) < 0.01
    
    def test_class_distribution(self, project_paths):
        """Test class distribution metrics"""
        metrics_path = project_paths['reports'] / 'analytics_metrics.json'
        
        with open(metrics_path) as f:
            metrics = json.load(f)
        
        # Check all 4 classes are present
        for i in range(4):
            assert f'class_{i}_count' in metrics
            assert f'class_{i}_percentage' in metrics
        
        # Check percentages sum to ~100%
        total_pct = sum(metrics[f'class_{i}_percentage'] for i in range(4))
        assert 99.0 < total_pct < 101.0
    
    def test_statistics_present(self, project_paths):
        """Test that statistics section exists"""
        metrics_path = project_paths['reports'] / 'analytics_metrics.json'
        
        with open(metrics_path) as f:
            metrics = json.load(f)
        
        assert 'statistics' in metrics
        assert isinstance(metrics['statistics'], dict)

@pytest.mark.unit
class TestReportGeneration:
    """Test report generation process"""
    
    def test_ml_results_csv_content(self, project_paths):
        """Test ML results CSV content"""
        import pandas as pd
        
        csv_path = project_paths['reports'] / 'ML_Model_Results.csv'
        df = pd.read_csv(csv_path)
        
        # Should have model names as index/first column
        assert len(df) == 3  # 3 models
        
        # Should have performance metrics
        expected_cols = ['accuracy', 'precision', 'recall', 'f1_score']
        for col in expected_cols:
            assert col in df.columns
    
    def test_report_completeness(self, project_paths):
        """Test that all expected reports exist"""
        reports_dir = project_paths['reports']
        
        expected_files = [
            'Mission_Analysis_Report.html',
            'Flight_Summary.csv',
            'ML_Model_Results.csv',
            'analytics_metrics.json'
        ]
        
        for filename in expected_files:
            file_path = reports_dir / filename
            assert file_path.exists(), f"{filename} not found"
