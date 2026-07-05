"""
Master Script: Execute All Pipeline Phases
Run complete Aircraft Flight Telemetry Analytics Platform
"""

import subprocess
import sys
from pathlib import Path
from datetime import datetime

class PipelineExecutor:
    def __init__(self):
        self.project_root = Path(__file__).parent.parent
        self.scripts_dir = self.project_root / "scripts"
        self.results = {}
        
    def run_phase(self, phase_num, phase_name, script_name):
        """Execute a pipeline phase"""
        print("\n" + "="*60)
        print(f"PHASE {phase_num}: {phase_name}")
        print("="*60)
        
        script_path = self.scripts_dir / script_name
        
        try:
            start_time = datetime.now()
            
            result = subprocess.run(
                [sys.executable, str(script_path)],
                capture_output=True,
                text=True,
                cwd=str(self.project_root)
            )
            
            end_time = datetime.now()
            duration = (end_time - start_time).total_seconds()
            
            print(result.stdout)
            
            if result.returncode == 0:
                print(f"[SUCCESS] Phase {phase_num} completed in {duration:.2f}s")
                self.results[phase_name] = {"status": "SUCCESS", "duration": duration}
                return True
            else:
                print(f"[ERROR] Phase {phase_num} failed:")
                print(result.stderr)
                self.results[phase_name] = {"status": "FAILED", "duration": duration}
                return False
                
        except Exception as e:
            print(f"[ERROR] Exception in Phase {phase_num}: {str(e)}")
            self.results[phase_name] = {"status": "ERROR", "duration": 0}
            return False
    
    def print_summary(self):
        """Print execution summary"""
        print("\n" + "="*60)
        print("PIPELINE EXECUTION SUMMARY")
        print("="*60)
        
        total_duration = 0
        success_count = 0
        
        for phase_name, result in self.results.items():
            status_symbol = "[OK]" if result["status"] == "SUCCESS" else "[FAIL]"
            print(f"{status_symbol} {phase_name}: {result['duration']:.2f}s")
            
            if result["status"] == "SUCCESS":
                success_count += 1
            total_duration += result["duration"]
        
        print("="*60)
        print(f"Completed: {success_count}/{len(self.results)} phases")
        print(f"Total Duration: {total_duration:.2f}s ({total_duration/60:.2f} minutes)")
        print("="*60)
    
    def run_all(self):
        """Execute complete pipeline"""
        print("="*60)
        print("AIRCRAFT FLIGHT TELEMETRY ANALYTICS PLATFORM")
        print("Master Pipeline Executor")
        print("="*60)
        print(f"Start Time: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        
        phases = [
            (1, "Dataset Loading", "phase1_dataset_loader.py"),
            (2, "Data Preprocessing", "phase2_preprocessing.py"),
            (3, "Database Setup", "phase3_database.py"),
            (4, "Analytics Engine", "phase4_analytics.py"),
            (7, "ML Model Training", "phase7_ml_models.py"),
            (8, "Report Generation", "phase8_reports.py"),
        ]
        
        for phase_num, phase_name, script_name in phases:
            success = self.run_phase(phase_num, phase_name, script_name)
            
            if not success:
                print(f"\n[WARNING] Phase {phase_num} failed, but continuing...")
        
        self.print_summary()
        
        print("\n" + "="*60)
        print("NEXT STEPS")
        print("="*60)
        print("1. Start API Server:")
        print("   python backend/api.py")
        print("   Access: http://127.0.0.1:8000/docs")
        print("\n2. Start Dashboard:")
        print("   python dashboards/app.py")
        print("   Access: http://127.0.0.1:8050")
        print("\n3. View Reports:")
        print("   reports/Mission_Analysis_Report.html")
        print("="*60)

def main():
    executor = PipelineExecutor()
    executor.run_all()

if __name__ == "__main__":
    main()
