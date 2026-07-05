"""
End-to-End Integration Tests
Tests complete pipeline flow
"""

import pytest
import subprocess
import sys
from pathlib import Path
import time

@pytest.mark.integration
@pytest.mark.slow
class TestEndToEndPipeline:
    """Test complete pipeline execution"""
    
    def test_project_structure(self, project_paths):
        """Test that all required directories exist"""
        required_dirs = ['data', 'database', 'models', 'reports', 'scripts', 'backend', 'dashboards']
        
        for dir_name in required_dirs:
            dir_path = project_paths['root'] / dir_name
            assert dir_path.exists(), f"Directory {dir_name} not found"
    
    def test_all_phase_scripts_exist(self, project_paths):
        """Test that all phase scripts exist"""
        scripts_dir = project_paths['scripts']
        
        required_scripts = [
            'phase1_dataset_loader.py',
            'phase2_preprocessing.py',
            'phase3_database.py',
            'phase4_analytics.py',
            'phase7_ml_models.py',
            'phase8_reports.py',
            'run_all_phases.py',
            'verify_platform.py'
        ]
        
        for script in required_scripts:
            script_path = scripts_dir / script
            assert script_path.exists(), f"Script {script} not found"
    
    def test_all_outputs_generated(self, project_paths):
        """Test that all expected outputs were generated"""
        expected_outputs = [
            project_paths['data'] / 'dataset_summary.json',
            project_paths['processed'] / 'processed_flight_data.parquet',
            project_paths['database'] / 'flight_telemetry.db',
            project_paths['models'] / 'gradient_boosting.pkl',
            project_paths['reports'] / 'Mission_Analysis_Report.html'
        ]
        
        for output_path in expected_outputs:
            assert output_path.exists(), f"Output {output_path.name} not found"
    
    def test_data_flow_consistency(self, project_paths):
        """Test data consistency across pipeline stages"""
        import json
        import pandas as pd
        
        # Load dataset summary
        with open(project_paths['data'] / 'dataset_summary.json') as f:
            summary = json.load(f)
        
        # Load processed data
        df = pd.read_parquet(project_paths['processed'] / 'processed_flight_data.parquet')
        
        # Load analytics
        with open(project_paths['reports'] / 'analytics_metrics.json') as f:
            analytics = json.load(f)
        
        # Check consistency
        assert summary['statistics']['total_flights'] == len(df)
        assert len(df) == analytics['total_flights']
    
    def test_verify_platform_script(self, project_paths):
        """Test platform verification script"""
        verify_script = project_paths['scripts'] / 'verify_platform.py'
        
        result = subprocess.run(
            [sys.executable, str(verify_script)],
            capture_output=True,
            text=True,
            cwd=str(project_paths['root'])
        )
        
        assert result.returncode == 0, "Verification script failed"
        assert "21/21" in result.stdout or "100" in result.stdout

@pytest.mark.integration
class TestDataPipeline:
    """Test data pipeline integration"""
    
    def test_raw_to_processed_pipeline(self, project_paths):
        """Test data flows from raw to processed"""
        import pandas as pd
        import json
        
        # Check processed data exists
        processed_path = project_paths['processed'] / 'processed_flight_data.parquet'
        assert processed_path.exists()
        
        # Load and validate
        df = pd.read_parquet(processed_path)
        assert len(df) > 0
        assert 'flight_id' in df.columns
        assert 'label' in df.columns
    
    def test_processed_to_database_pipeline(self, project_paths):
        """Test data flows from processed to database"""
        from sqlalchemy import create_engine
        import pandas as pd
        
        # Load from database
        db_path = project_paths['database'] / 'flight_telemetry.db'
        engine = create_engine(f'sqlite:///{db_path}')
        
        df_db = pd.read_sql_query("SELECT COUNT(*) as count FROM flights", engine)
        count = df_db['count'].iloc[0]
        
        # Load from processed file
        df_processed = pd.read_parquet(project_paths['processed'] / 'processed_flight_data.parquet')
        
        # Should match
        assert count == len(df_processed)
    
    def test_processed_to_ml_pipeline(self, project_paths):
        """Test data flows from processed to ML models"""
        import pandas as pd
        import joblib
        
        # Load processed data
        df = pd.read_parquet(project_paths['processed'] / 'processed_flight_data.parquet')
        
        # Load model
        model = joblib.load(project_paths['models'] / 'gradient_boosting.pkl')
        
        # Get features
        feature_cols = [col for col in df.columns if col not in ['flight_id', 'label']]
        X_sample = df[feature_cols].head(10).values
        
        # Should be able to predict
        predictions = model.predict(X_sample)
        assert len(predictions) == 10

@pytest.mark.integration
class TestSystemIntegration:
    """Test system-level integration"""
    
    def test_all_components_accessible(self, project_paths):
        """Test that all major components are accessible"""
        # Check backend
        backend_path = project_paths['root'] / 'backend' / 'api.py'
        assert backend_path.exists()
        
        # Check dashboard
        dashboard_path = project_paths['root'] / 'dashboards' / 'app.py'
        assert dashboard_path.exists()
        
        # Check models
        models_dir = project_paths['models']
        assert len(list(models_dir.glob('*.pkl'))) >= 3
        
        # Check reports
        reports_dir = project_paths['reports']
        assert len(list(reports_dir.glob('*.html'))) >= 1
    
    def test_documentation_complete(self, project_paths):
        """Test that documentation is complete"""
        root = project_paths['root']
        
        required_docs = [
            'README.md',
            'QUICKSTART.md',
            'requirements.txt'
        ]
        
        for doc in required_docs:
            doc_path = root / doc
            assert doc_path.exists(), f"Documentation {doc} not found"
    
    def test_batch_files_exist(self, project_paths):
        """Test that batch files exist for easy startup"""
        root = project_paths['root']
        
        batch_files = [
            'start_all.bat',
            'start_api.bat',
            'start_dashboard.bat'
        ]
        
        for batch in batch_files:
            batch_path = root / batch
            assert batch_path.exists(), f"Batch file {batch} not found"

@pytest.mark.integration
@pytest.mark.slow
class TestPerformance:
    """Test system performance"""
    
    def test_data_loading_performance(self, project_paths):
        """Test data loading is reasonably fast"""
        import pandas as pd
        import time
        
        start = time.time()
        df = pd.read_parquet(project_paths['processed'] / 'processed_flight_data.parquet')
        duration = time.time() - start
        
        assert duration < 5.0, f"Data loading took {duration}s (> 5s)"
        assert len(df) == 99837
    
    def test_model_loading_performance(self, project_paths):
        """Test model loading is fast"""
        import joblib
        import time
        
        start = time.time()
        model = joblib.load(project_paths['models'] / 'gradient_boosting.pkl')
        duration = time.time() - start
        
        assert duration < 2.0, f"Model loading took {duration}s (> 2s)"
    
    def test_prediction_performance(self, project_paths, ml_test_features):
        """Test prediction is fast"""
        import joblib
        import time
        
        model = joblib.load(project_paths['models'] / 'gradient_boosting.pkl')
        
        start = time.time()
        predictions = model.predict(ml_test_features)
        duration = time.time() - start
        
        assert duration < 0.1, f"Prediction took {duration}s (> 0.1s)"
