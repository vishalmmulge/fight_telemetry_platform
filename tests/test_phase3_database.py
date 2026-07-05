"""
Unit Tests: Database Integration (Phase 3)
Tests for database schema and operations
"""

import pytest
import json
from pathlib import Path
from sqlalchemy import create_engine, inspect
import pandas as pd

@pytest.mark.unit
@pytest.mark.integration
class TestDatabase:
    """Test database functionality"""
    
    def test_database_file_exists(self, project_paths):
        """Test that database file exists"""
        db_path = project_paths['database'] / 'flight_telemetry.db'
        assert db_path.exists(), "Database file not found"
    
    def test_schema_file_exists(self, project_paths):
        """Test that schema file exists"""
        schema_path = project_paths['database'] / 'schema.json'
        assert schema_path.exists(), "Schema file not found"
    
    def test_schema_structure(self, project_paths):
        """Test schema JSON structure"""
        schema_path = project_paths['database'] / 'schema.json'
        
        with open(schema_path) as f:
            schema = json.load(f)
        
        assert 'tables' in schema
        assert len(schema['tables']) > 0
    
    def test_database_connection(self, project_paths):  
        """Test database connection"""
        from sqlalchemy import text
        db_path = project_paths['database'] / 'flight_telemetry.db'
        engine = create_engine(f'sqlite:///{db_path}')
        
        # Test connection
        with engine.connect() as conn:
            result = conn.execute(text("SELECT 1")).scalar()
            assert result == 1
    
    def test_tables_exist(self, project_paths):
        """Test that required tables exist"""
        db_path = project_paths['database'] / 'flight_telemetry.db'
        engine = create_engine(f'sqlite:///{db_path}')
        
        inspector = inspect(engine)
        tables = inspector.get_table_names()
        
        assert 'flights' in tables, "Flights table not found"
    
    def test_flights_table_has_data(self, project_paths):
        """Test that flights table has data"""
        db_path = project_paths['database'] / 'flight_telemetry.db'
        engine = create_engine(f'sqlite:///{db_path}')
        
        df = pd.read_sql_query("SELECT COUNT(*) as count FROM flights", engine)
        count = df['count'].iloc[0]
        
        assert count == 99837, f"Expected 99837 flights, got {count}"
    
    def test_flights_table_columns(self, project_paths):
        """Test flights table has required columns"""
        db_path = project_paths['database'] / 'flight_telemetry.db'
        engine = create_engine(f'sqlite:///{db_path}')
        
        inspector = inspect(engine)
        columns = [col['name'] for col in inspector.get_columns('flights')]
        
        assert 'flight_id' in columns
        assert 'label' in columns
    
    def test_query_flights_by_label(self, project_paths):
        """Test querying flights by label"""
        db_path = project_paths['database'] / 'flight_telemetry.db'
        engine = create_engine(f'sqlite:///{db_path}')
        
        # Query nominal flights (label = 0)
        df = pd.read_sql_query("SELECT * FROM flights WHERE label = 0 LIMIT 10", engine)
        
        assert len(df) == 10
        assert all(df['label'] == 0)
    
    def test_database_integrity(self, project_paths):
        """Test database integrity constraints"""
        db_path = project_paths['database'] / 'flight_telemetry.db'
        engine = create_engine(f'sqlite:///{db_path}')
        
        # Check for NULL values in required fields
        df = pd.read_sql_query(
            "SELECT COUNT(*) as count FROM flights WHERE flight_id IS NULL OR label IS NULL", 
            engine
        )
        
        null_count = df['count'].iloc[0]
        assert null_count == 0, f"Found {null_count} NULL values in required fields"

@pytest.mark.unit
class TestDatabaseOperations:
    """Test database CRUD operations"""
    
    def test_select_operation(self, project_paths):
        """Test SELECT operation"""
        db_path = project_paths['database'] / 'flight_telemetry.db'
        engine = create_engine(f'sqlite:///{db_path}')
        
        df = pd.read_sql_query("SELECT * FROM flights LIMIT 5", engine)
        assert len(df) == 5
    
    def test_count_by_class(self, project_paths):
        """Test counting by class"""
        db_path = project_paths['database'] / 'flight_telemetry.db'
        engine = create_engine(f'sqlite:///{db_path}')
        
        query = """
        SELECT label, COUNT(*) as count 
        FROM flights 
        GROUP BY label 
        ORDER BY label
        """
        df = pd.read_sql_query(query, engine)
        
        assert len(df) == 4  # 4 classes
        assert df['label'].tolist() == [0, 1, 2, 3]
