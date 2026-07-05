"""
Phase 4: Flight Analytics Engine
Calculate performance metrics and KPIs
"""

import pandas as pd
import numpy as np
from pathlib import Path
import json

class FlightAnalyticsEngine:
    def __init__(self, data_path):
        self.df = pd.read_parquet(data_path)
        self.metrics = {}
        
    def calculate_performance_metrics(self):
        """Calculate flight performance KPIs"""
        print("Calculating performance metrics...")
        
        # Overall metrics
        self.metrics['total_flights'] = int(len(self.df))
        self.metrics['nominal_flights'] = int((self.df['label'] == 0).sum())
        self.metrics['anomalous_flights'] = int((self.df['label'] != 0).sum())
        self.metrics['anomaly_rate'] = round((self.metrics['anomalous_flights'] / self.metrics['total_flights']) * 100, 2)
        
        # Parameter statistics (using first 5 params as examples)
        for i in range(5):
            self.metrics[f'param_{i}_avg_mean'] = float(self.df[f'p{i}_mean'].mean())
            self.metrics[f'param_{i}_avg_std'] = float(self.df[f'p{i}_std'].mean())
            self.metrics[f'param_{i}_global_max'] = float(self.df[f'p{i}_max'].max())
            self.metrics[f'param_{i}_global_min'] = float(self.df[f'p{i}_min'].min())
        
        # Class-wise metrics
        for cls in range(4):
            class_data = self.df[self.df['label'] == cls]
            self.metrics[f'class_{cls}_count'] = int(len(class_data))
            self.metrics[f'class_{cls}_percentage'] = round((len(class_data) / len(self.df)) * 100, 2)
        
        print(f"[OK] Calculated {len(self.metrics)} metrics")
        
    def calculate_flight_statistics(self):
        """Calculate flight segment statistics"""
        print("Calculating flight statistics...")
        
        stats = {
            'average_stability': {
                'mean': float(self.df[[f'p{i}_std' for i in range(5)]].mean().mean()),
                'description': 'Average parameter stability across flights'
            },
            'performance_score': {
                'nominal': 100.0,
                'anomaly_type_1': 85.0,
                'anomaly_type_2': 70.0,
                'anomaly_type_3': 50.0
            },
            'risk_assessment': {
                'low_risk_flights': int((self.df['label'] == 0).sum()),
                'medium_risk_flights': int((self.df['label'] == 1).sum()),
                'high_risk_flights': int((self.df['label'].isin([2, 3])).sum())
            }
        }
        
        self.metrics['statistics'] = stats
        print("[OK] Flight statistics calculated")
        
    def generate_kpi_summary(self):
        """Generate KPI summary"""
        kpi = {
            'Mission Overview': {
                'Total Flights': f"{self.metrics['total_flights']:,}",
                'Nominal Flights': f"{self.metrics['nominal_flights']:,}",
                'Anomalous Flights': f"{self.metrics['anomalous_flights']:,}",
                'Anomaly Rate': f"{self.metrics['anomaly_rate']}%"
            },
            'Class Distribution': {
                f'Class 0 (Nominal)': f"{self.metrics['class_0_percentage']}%",
                f'Class 1 (Anomaly-1)': f"{self.metrics['class_1_percentage']}%",
                f'Class 2 (Anomaly-2)': f"{self.metrics['class_2_percentage']}%",
                f'Class 3 (Anomaly-3)': f"{self.metrics['class_3_percentage']}%"
            },
            'Risk Assessment': {
                'Low Risk': f"{self.metrics['statistics']['risk_assessment']['low_risk_flights']:,}",
                'Medium Risk': f"{self.metrics['statistics']['risk_assessment']['medium_risk_flights']:,}",
                'High Risk': f"{self.metrics['statistics']['risk_assessment']['high_risk_flights']:,}"
            }
        }
        
        return kpi
        
    def save_metrics(self, output_path):
        """Save analytics metrics"""
        Path(output_path).parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_path, 'w') as f:
            json.dump(self.metrics, f, indent=2)
        
        print(f"[OK] Metrics saved to {Path(output_path).name}")
        
    def run_analytics(self, output_path):
        """Execute complete analytics"""
        print("="*60)
        print("FLIGHT ANALYTICS ENGINE")
        print("="*60)
        
        self.calculate_performance_metrics()
        self.calculate_flight_statistics()
        
        kpi = self.generate_kpi_summary()
        
        print("\n" + "="*60)
        print("KEY PERFORMANCE INDICATORS")
        print("="*60)
        for category, metrics in kpi.items():
            print(f"\n{category}:")
            for key, value in metrics.items():
                print(f"  {key}: {value}")
        print("="*60)
        
        self.save_metrics(output_path)
        
        return self.metrics

def main():
    data_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\data\processed\processed_flight_data.parquet"
    output_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\reports\analytics_metrics.json"
    
    engine = FlightAnalyticsEngine(data_path)
    engine.run_analytics(output_path)
    
    print("\n[SUCCESS] Analytics complete!")

if __name__ == "__main__":
    main()
