"""
Verification Script: Check Platform Status
"""

from pathlib import Path
import json

class PlatformVerifier:
    def __init__(self):
        self.project_root = Path(__file__).parent.parent
        self.checks = []
        
    def check_file(self, filepath, description):
        """Check if file exists"""
        full_path = self.project_root / filepath
        exists = full_path.exists()
        
        status = "[OK]" if exists else "[MISSING]"
        self.checks.append((description, exists))
        print(f"{status} {description}")
        
        if exists and full_path.suffix == '.json':
            try:
                with open(full_path) as f:
                    data = json.load(f)
                    if isinstance(data, dict):
                        print(f"      Keys: {list(data.keys())[:5]}")
            except:
                pass
        
        return exists
    
    def run_verification(self):
        """Run all verification checks"""
        print("="*60)
        print("PLATFORM VERIFICATION")
        print("="*60)
        
        print("\n1. Dataset Files:")
        self.check_file("data/dataset_summary.json", "Dataset Summary")
        
        print("\n2. Processed Data:")
        self.check_file("data/processed/processed_flight_data.parquet", "Parquet Data")
        self.check_file("data/processed/processed_flight_data.csv", "CSV Data")
        self.check_file("data/processed/data_quality_metrics.json", "Quality Metrics")
        
        print("\n3. Database:")
        self.check_file("database/flight_telemetry.db", "SQLite Database")
        self.check_file("database/schema.json", "Database Schema")
        
        print("\n4. Analytics:")
        self.check_file("reports/analytics_metrics.json", "Analytics Metrics")
        
        print("\n5. ML Models:")
        self.check_file("models/isolation_forest.pkl", "Isolation Forest Model")
        self.check_file("models/random_forest.pkl", "Random Forest Model")
        self.check_file("models/gradient_boosting.pkl", "Gradient Boosting Model")
        self.check_file("models/model_results.json", "Model Results")
        
        print("\n6. Reports:")
        self.check_file("reports/Mission_Analysis_Report.html", "HTML Report")
        self.check_file("reports/Flight_Summary.csv", "CSV Summary")
        self.check_file("reports/ML_Model_Results.csv", "ML Results CSV")
        
        print("\n7. Backend:")
        self.check_file("backend/api.py", "FastAPI Backend")
        
        print("\n8. Dashboard:")
        self.check_file("dashboards/app.py", "Dash Dashboard")
        
        print("\n9. Docker:")
        self.check_file("Dockerfile", "Dockerfile")
        self.check_file("docker-compose.yml", "Docker Compose")
        
        print("\n10. Documentation:")
        self.check_file("README.md", "README")
        self.check_file("QUICKSTART.md", "Quick Start Guide")
        self.check_file("requirements.txt", "Requirements")
        
        # Summary
        total = len(self.checks)
        passed = sum(1 for _, status in self.checks if status)
        
        print("\n" + "="*60)
        print("VERIFICATION SUMMARY")
        print("="*60)
        print(f"Total Checks: {total}")
        print(f"Passed: {passed}")
        print(f"Failed: {total - passed}")
        print(f"Success Rate: {(passed/total)*100:.1f}%")
        print("="*60)
        
        if passed == total:
            print("\n[SUCCESS] All components verified! Platform is ready.")
            print("\nNext Steps:")
            print("1. python backend/api.py       (Start API Server)")
            print("2. python dashboards/app.py    (Start Dashboard)")
            print("3. Open reports/Mission_Analysis_Report.html")
        else:
            print("\n[WARNING] Some components are missing.")
            print("Run: python scripts/run_all_phases.py")
        
        return passed == total

def main():
    verifier = PlatformVerifier()
    verifier.run_verification()

if __name__ == "__main__":
    main()
