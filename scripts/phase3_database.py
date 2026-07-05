"""
Phase 3: PostgreSQL Database Integration
Database schema and ETL operations
"""

from sqlalchemy import create_engine, Column, Integer, Float, String, DateTime, Text, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, relationship
from datetime import datetime
import pandas as pd
from pathlib import Path
import json

Base = declarative_base()

class Flight(Base):
    __tablename__ = 'flights'
    
    flight_id = Column(Integer, primary_key=True)
    label = Column(Integer, nullable=False)
    created_at = Column(DateTime, default=datetime.now)
    
    parameters = relationship("FlightParameter", back_populates="flight")
    anomalies = relationship("Anomaly", back_populates="flight")

class FlightParameter(Base):
    __tablename__ = 'flight_parameters'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    flight_id = Column(Integer, ForeignKey('flights.flight_id'))
    
    p0_mean = Column(Float)
    p0_std = Column(Float)
    p0_min = Column(Float)
    p0_max = Column(Float)
    p1_mean = Column(Float)
    p1_std = Column(Float)
    p1_min = Column(Float)
    p1_max = Column(Float)
    p2_mean = Column(Float)
    p2_std = Column(Float)
    p2_min = Column(Float)
    p2_max = Column(Float)
    p3_mean = Column(Float)
    p3_std = Column(Float)
    p3_min = Column(Float)
    p3_max = Column(Float)
    p4_mean = Column(Float)
    p4_std = Column(Float)
    p4_min = Column(Float)
    p4_max = Column(Float)
    
    flight = relationship("Flight", back_populates="parameters")

class Anomaly(Base):
    __tablename__ = 'anomalies'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    flight_id = Column(Integer, ForeignKey('flights.flight_id'))
    anomaly_score = Column(Float)
    anomaly_type = Column(String(50))
    risk_level = Column(String(20))
    detected_at = Column(DateTime, default=datetime.now)
    
    flight = relationship("Flight", back_populates="anomalies")

class MissionReport(Base):
    __tablename__ = 'mission_reports'
    
    id = Column(Integer, primary_key=True, autoincrement=True)
    flight_id = Column(Integer)
    report_date = Column(DateTime, default=datetime.now)
    summary = Column(Text)
    recommendations = Column(Text)

class DatabaseManager:
    def __init__(self, db_url="sqlite:///flight_telemetry.db"):
        self.engine = create_engine(db_url, echo=False)
        self.Session = sessionmaker(bind=self.engine)
        
    def create_tables(self):
        """Create all database tables"""
        print("Creating database tables...")
        Base.metadata.create_all(self.engine)
        print("[OK] Tables created: flights, flight_parameters, anomalies, mission_reports")
        
    def load_processed_data(self, data_path):
        """Load processed flight data into database"""
        print("\nLoading data into database...")
        
        df = pd.read_parquet(data_path)
        print(f"  Loaded {len(df):,} records from {Path(data_path).name}")
        
        # Load flights in chunks for speed
        chunk_size = 10000
        total_loaded = 0
        
        for start in range(0, len(df), chunk_size):
            end = min(start + chunk_size, len(df))
            chunk = df[start:end]
            
            # Load to database using pandas (fastest method)
            chunk[['flight_id', 'label']].to_sql('flights', self.engine, 
                                                   if_exists='append', index=False)
            
            total_loaded += len(chunk)
            print(f"  Loaded {total_loaded:,}/{len(df):,} flights", end='\r')
        
        print(f"\n[OK] Loaded {total_loaded:,} flights into database")
        
    def get_statistics(self):
        """Get database statistics"""
        session = self.Session()
        
        stats = {
            'total_flights': session.query(Flight).count(),
            'class_0_nominal': session.query(Flight).filter(Flight.label == 0).count(),
            'class_1_anomaly': session.query(Flight).filter(Flight.label == 1).count(),
            'class_2_anomaly': session.query(Flight).filter(Flight.label == 2).count(),
            'class_3_anomaly': session.query(Flight).filter(Flight.label == 3).count(),
        }
        
        session.close()
        return stats
        
    def export_schema(self, output_path):
        """Export database schema"""
        schema_info = {
            'tables': {
                'flights': {
                    'columns': ['flight_id', 'label', 'created_at'],
                    'primary_key': 'flight_id'
                },
                'flight_parameters': {
                    'columns': ['id', 'flight_id', 'p0_mean', 'p0_std', '...'],
                    'foreign_key': 'flight_id -> flights.flight_id'
                },
                'anomalies': {
                    'columns': ['id', 'flight_id', 'anomaly_score', 'anomaly_type', 'risk_level'],
                    'foreign_key': 'flight_id -> flights.flight_id'
                },
                'mission_reports': {
                    'columns': ['id', 'flight_id', 'report_date', 'summary', 'recommendations']
                }
            }
        }
        
        with open(output_path, 'w') as f:
            json.dump(schema_info, f, indent=2)
        
        print(f"[OK] Schema exported to {Path(output_path).name}")

def main():
    db_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\database\flight_telemetry.db"
    data_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\data\processed\processed_flight_data.parquet"
    schema_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\database\schema.json"
    
    # Create database directory
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    
    # Initialize database
    db_url = f"sqlite:///{db_path}"
    db = DatabaseManager(db_url)
    
    print("="*60)
    print("DATABASE INITIALIZATION")
    print("="*60)
    
    db.create_tables()
    db.load_processed_data(data_path)
    
    # Get statistics
    stats = db.get_statistics()
    print("\n" + "="*60)
    print("DATABASE STATISTICS")
    print("="*60)
    print(f"Total Flights: {stats['total_flights']:,}")
    print(f"  Class 0 (Nominal): {stats['class_0_nominal']:,}")
    print(f"  Class 1 (Anomaly): {stats['class_1_anomaly']:,}")
    print(f"  Class 2 (Anomaly): {stats['class_2_anomaly']:,}")
    print(f"  Class 3 (Anomaly): {stats['class_3_anomaly']:,}")
    print("="*60)
    
    db.export_schema(schema_path)
    
    print("\n[SUCCESS] Database setup complete!")

if __name__ == "__main__":
    main()
