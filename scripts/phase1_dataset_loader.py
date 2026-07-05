"""
Phase 1: Dataset Loading and Inspection
Loads NASA DASHlink Flight Data and generates metadata summary
"""

import numpy as np
import json
from pathlib import Path
from datetime import datetime

class DatasetLoader:
    def __init__(self, dataset_path):
        self.dataset_path = Path(dataset_path)
        self.data = None
        self.metadata = {}
        
    def load_dataset(self):
        """Load NPZ dataset"""
        print(f"Loading dataset from: {self.dataset_path}")
        self.data = np.load(self.dataset_path, allow_pickle=True)
        print(f"[OK] Dataset loaded successfully")
        return self.data
    
    def inspect_dataset(self):
        """Inspect dataset structure"""
        print("\n" + "="*60)
        print("DATASET INSPECTION")
        print("="*60)
        
        arrays_info = {}
        
        for key in self.data.files:
            arr = self.data[key]
            info = {
                'shape': arr.shape,
                'dtype': str(arr.dtype),
                'size': int(arr.size),
                'dimensions': len(arr.shape)
            }
            
            if arr.dtype in [np.float32, np.float64, np.int32, np.int64]:
                info['min'] = float(np.min(arr))
                info['max'] = float(np.max(arr))
                info['mean'] = float(np.mean(arr))
                info['std'] = float(np.std(arr))
            
            arrays_info[key] = info
            
            print(f"\nArray: {key}")
            print(f"  Shape: {arr.shape}")
            print(f"  Type: {arr.dtype}")
            print(f"  Size: {arr.size:,}")
            
        return arrays_info
    
    def identify_features(self):
        """Identify telemetry features and labels"""
        features = {}
        
        for key in self.data.files:
            arr = self.data[key]
            
            if 'label' in key.lower() or 'target' in key.lower() or 'class' in key.lower():
                features['target'] = key
                features['classes'] = np.unique(arr).tolist()
                features['n_classes'] = len(np.unique(arr))
                print(f"\n[OK] Target Variable: {key}")
                print(f"  Classes: {features['classes']}")
                print(f"  Distribution: {np.bincount(arr.flatten().astype(int)).tolist()}")
                
            elif len(arr.shape) == 3:  # Telemetry time series
                features['telemetry_data'] = key
                features['n_flights'] = arr.shape[0]
                features['n_timesteps'] = arr.shape[1]
                features['n_features'] = arr.shape[2]
                print(f"\n[OK] Telemetry Data: {key}")
                print(f"  Flights: {arr.shape[0]:,}")
                print(f"  Timesteps: {arr.shape[1]}")
                print(f"  Features: {arr.shape[2]}")
        
        return features
    
    def generate_metadata_summary(self, output_path):
        """Generate comprehensive metadata summary"""
        arrays_info = self.inspect_dataset()
        features_info = self.identify_features()
        
        self.metadata = {
            'dataset_info': {
                'name': 'NASA DASHlink Flight Data',
                'source': 'DASHlink_full_fourclass_raw_comp.npz',
                'loaded_at': datetime.now().isoformat(),
                'file_size_mb': self.dataset_path.stat().st_size / (1024**2)
            },
            'arrays': arrays_info,
            'features': features_info,
            'statistics': {
                'total_arrays': len(self.data.files),
                'total_flights': features_info.get('n_flights', 0),
                'total_timesteps': features_info.get('n_timesteps', 0),
                'total_features': features_info.get('n_features', 0),
                'total_data_points': (
                    features_info.get('n_flights', 0) * 
                    features_info.get('n_timesteps', 0) * 
                    features_info.get('n_features', 0)
                )
            }
        }
        
        # Save metadata
        output_file = Path(output_path)
        output_file.parent.mkdir(parents=True, exist_ok=True)
        
        with open(output_file, 'w') as f:
            json.dump(self.metadata, f, indent=2)
        
        print(f"\n[OK] Metadata saved to: {output_file}")
        
        print("\n" + "="*60)
        print("SUMMARY")
        print("="*60)
        print(f"Total Flights: {self.metadata['statistics']['total_flights']:,}")
        print(f"Total Data Points: {self.metadata['statistics']['total_data_points']:,}")
        print(f"File Size: {self.metadata['dataset_info']['file_size_mb']:.2f} MB")
        
        return self.metadata

def main():
    """Main execution"""
    dataset_path = r"C:\Users\visha\Desktop\LIFE\TELEMENTRY\DASHlink_full_fourclass_raw_comp.npz"
    output_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\data\dataset_summary.json"
    
    loader = DatasetLoader(dataset_path)
    loader.load_dataset()
    loader.generate_metadata_summary(output_path)

if __name__ == "__main__":
    main()
