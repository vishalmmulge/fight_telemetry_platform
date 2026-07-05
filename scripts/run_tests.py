"""
Automated Test Runner
Run all tests with different configurations
"""

import subprocess
import sys
from pathlib import Path
import argparse

class TestRunner:
    def __init__(self):
        self.project_root = Path(__file__).parent.parent
        self.results = {}
        
    def run_all_tests(self, verbose=False):
        """Run all tests"""
        print("="*60)
        print("RUNNING ALL TESTS")
        print("="*60)
        
        cmd = [sys.executable, '-m', 'pytest', 'tests/', '-v']
        if verbose:
            cmd.append('-vv')
        
        result = subprocess.run(cmd, cwd=str(self.project_root))
        return result.returncode == 0
    
    def run_unit_tests(self):
        """Run only unit tests"""
        print("\n" + "="*60)
        print("RUNNING UNIT TESTS")
        print("="*60)
        
        cmd = [sys.executable, '-m', 'pytest', 'tests/', '-m', 'unit', '-v']
        result = subprocess.run(cmd, cwd=str(self.project_root))
        return result.returncode == 0
    
    def run_integration_tests(self):
        """Run only integration tests"""
        print("\n" + "="*60)
        print("RUNNING INTEGRATION TESTS")
        print("="*60)
        
        cmd = [sys.executable, '-m', 'pytest', 'tests/', '-m', 'integration', '-v']
        result = subprocess.run(cmd, cwd=str(self.project_root))
        return result.returncode == 0
    
    def run_api_tests(self):
        """Run API tests"""
        print("\n" + "="*60)
        print("RUNNING API TESTS")
        print("="*60)
        print("NOTE: API server must be running (python backend/api.py)")
        print()
        
        cmd = [sys.executable, '-m', 'pytest', 'tests/', '-m', 'api', '-v']
        result = subprocess.run(cmd, cwd=str(self.project_root))
        return result.returncode == 0
    
    def run_ml_tests(self):
        """Run ML tests"""
        print("\n" + "="*60)
        print("RUNNING ML TESTS")
        print("="*60)
        
        cmd = [sys.executable, '-m', 'pytest', 'tests/', '-m', 'ml', '-v']
        result = subprocess.run(cmd, cwd=str(self.project_root))
        return result.returncode == 0
    
    def run_with_coverage(self):
        """Run tests with coverage report"""
        print("\n" + "="*60)
        print("RUNNING TESTS WITH COVERAGE")
        print("="*60)
        
        cmd = [
            sys.executable, '-m', 'pytest', 
            'tests/', 
            '--cov=scripts',
            '--cov=backend',
            '--cov=dashboards',
            '--cov-report=html',
            '--cov-report=term-missing',
            '-v'
        ]
        
        result = subprocess.run(cmd, cwd=str(self.project_root))
        
        if result.returncode == 0:
            print("\n[OK] Coverage report generated: htmlcov/index.html")
        
        return result.returncode == 0
    
    def run_fast_tests(self):
        """Run fast tests only (exclude slow tests)"""
        print("\n" + "="*60)
        print("RUNNING FAST TESTS")
        print("="*60)
        
        cmd = [sys.executable, '-m', 'pytest', 'tests/', '-m', 'not slow', '-v']
        result = subprocess.run(cmd, cwd=str(self.project_root))
        return result.returncode == 0
    
    def run_specific_test_file(self, test_file):
        """Run specific test file"""
        print(f"\n{'='*60}")
        print(f"RUNNING {test_file}")
        print("="*60)
        
        test_path = self.project_root / 'tests' / test_file
        if not test_path.exists():
            print(f"[ERROR] Test file not found: {test_file}")
            return False
        
        cmd = [sys.executable, '-m', 'pytest', str(test_path), '-v']
        result = subprocess.run(cmd, cwd=str(self.project_root))
        return result.returncode == 0
    
    def generate_test_report(self):
        """Generate detailed test report"""
        print("\n" + "="*60)
        print("GENERATING TEST REPORT")
        print("="*60)
        
        cmd = [
            sys.executable, '-m', 'pytest',
            'tests/',
            '--html=test_report.html',
            '--self-contained-html',
            '-v'
        ]
        
        result = subprocess.run(cmd, cwd=str(self.project_root))
        
        if result.returncode == 0:
            print("\n[OK] Test report generated: test_report.html")
        
        return result.returncode == 0

def main():
    parser = argparse.ArgumentParser(description='Run automated tests')
    parser.add_argument('--all', action='store_true', help='Run all tests')
    parser.add_argument('--unit', action='store_true', help='Run unit tests only')
    parser.add_argument('--integration', action='store_true', help='Run integration tests only')
    parser.add_argument('--api', action='store_true', help='Run API tests only')
    parser.add_argument('--ml', action='store_true', help='Run ML tests only')
    parser.add_argument('--fast', action='store_true', help='Run fast tests only')
    parser.add_argument('--coverage', action='store_true', help='Run with coverage report')
    parser.add_argument('--report', action='store_true', help='Generate HTML report')
    parser.add_argument('--file', type=str, help='Run specific test file')
    parser.add_argument('--verbose', action='store_true', help='Verbose output')
    
    args = parser.parse_args()
    
    runner = TestRunner()
    
    if args.file:
        success = runner.run_specific_test_file(args.file)
    elif args.unit:
        success = runner.run_unit_tests()
    elif args.integration:
        success = runner.run_integration_tests()
    elif args.api:
        success = runner.run_api_tests()
    elif args.ml:
        success = runner.run_ml_tests()
    elif args.fast:
        success = runner.run_fast_tests()
    elif args.coverage:
        success = runner.run_with_coverage()
    elif args.report:
        success = runner.generate_test_report()
    elif args.all:
        success = runner.run_all_tests(verbose=args.verbose)
    else:
        # Default: run all tests
        print("No specific test type selected. Running all tests...")
        print("Use --help to see available options")
        print()
        success = runner.run_all_tests(verbose=args.verbose)
    
    print("\n" + "="*60)
    if success:
        print("[SUCCESS] All tests passed!")
    else:
        print("[FAILED] Some tests failed. Check output above.")
    print("="*60)
    
    sys.exit(0 if success else 1)

if __name__ == "__main__":
    main()
