"""
Phase 7: Machine Learning Anomaly Detection
Train and evaluate multiple ML models
"""

import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest, RandomForestClassifier, GradientBoostingClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import classification_report, accuracy_score, precision_score, recall_score, f1_score, roc_auc_score
import joblib
from pathlib import Path
import json
import warnings

warnings.filterwarnings('ignore')

class AnomalyDetectionSystem:
    def __init__(self, data_path):
        self.df = pd.read_parquet(data_path)
        self.X = None
        self.y = None
        self.X_train = None
        self.X_test = None
        self.y_train = None
        self.y_test = None
        self.models = {}
        self.results = {}
        
    def prepare_data(self):
        """Prepare features and labels"""
        print("Preparing data...")
        
        # Features (exclude flight_id and label)
        feature_cols = [col for col in self.df.columns if col not in ['flight_id', 'label']]
        self.X = self.df[feature_cols].values
        self.y = self.df['label'].values
        
        # Binary classification: 0=normal, 1=anomaly
        self.y_binary = (self.y > 0).astype(int)
        
        # Train-test split
        self.X_train, self.X_test, self.y_train, self.y_test = train_test_split(
            self.X, self.y_binary, test_size=0.2, random_state=42, stratify=self.y_binary
        )
        
        print(f"[OK] Training: {len(self.X_train):,} | Testing: {len(self.X_test):,}")
        
    def train_isolation_forest(self):
        """Train Isolation Forest"""
        print("\nTraining Isolation Forest...")
        
        model = IsolationForest(
            contamination=0.1,
            random_state=42,
            n_estimators=100,
            max_samples=256,
            n_jobs=-1
        )
        
        model.fit(self.X_train)
        
        # Predict (-1 for anomalies, 1 for normal)
        y_pred = model.predict(self.X_test)
        y_pred = (y_pred == -1).astype(int)  # Convert to 0/1
        
        self.models['isolation_forest'] = model
        self.evaluate_model('Isolation Forest', y_pred)
        
    def train_random_forest(self):
        """Train Random Forest Classifier"""
        print("\nTraining Random Forest...")
        
        model = RandomForestClassifier(
            n_estimators=100,
            max_depth=10,
            random_state=42,
            n_jobs=-1
        )
        
        model.fit(self.X_train, self.y_train)
        y_pred = model.predict(self.X_test)
        
        self.models['random_forest'] = model
        self.evaluate_model('Random Forest', y_pred)
        
    def train_gradient_boosting(self):
        """Train Gradient Boosting Classifier"""
        print("\nTraining Gradient Boosting...")
        
        model = GradientBoostingClassifier(
            n_estimators=100,
            max_depth=5,
            learning_rate=0.1,
            random_state=42
        )
        
        model.fit(self.X_train, self.y_train)
        y_pred = model.predict(self.X_test)
        
        self.models['gradient_boosting'] = model
        self.evaluate_model('Gradient Boosting', y_pred)
        
    def evaluate_model(self, model_name, y_pred):
        """Evaluate model performance"""
        acc = accuracy_score(self.y_test, y_pred)
        prec = precision_score(self.y_test, y_pred, zero_division=0)
        rec = recall_score(self.y_test, y_pred, zero_division=0)
        f1 = f1_score(self.y_test, y_pred, zero_division=0)
        
        self.results[model_name] = {
            'accuracy': round(float(acc), 4),
            'precision': round(float(prec), 4),
            'recall': round(float(rec), 4),
            'f1_score': round(float(f1), 4)
        }
        
        print(f"[OK] {model_name} - Accuracy: {acc:.4f} | F1: {f1:.4f}")
        
    def save_models(self, output_dir):
        """Save trained models"""
        print("\nSaving models...")
        
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        for name, model in self.models.items():
            model_file = output_path / f"{name}.pkl"
            joblib.dump(model, model_file)
            print(f"[OK] Saved {name}")
        
        # Save results
        results_file = output_path / "model_results.json"
        with open(results_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        print(f"[OK] Results saved to {results_file.name}")
        
    def print_summary(self):
        """Print model comparison"""
        print("\n" + "="*60)
        print("MODEL PERFORMANCE COMPARISON")
        print("="*60)
        
        df_results = pd.DataFrame(self.results).T
        print(df_results.to_string())
        
        # Best model
        best_model = max(self.results.items(), key=lambda x: x[1]['f1_score'])
        print(f"\n[BEST] {best_model[0]} - F1 Score: {best_model[1]['f1_score']}")
        print("="*60)
        
    def run_training(self, output_dir):
        """Execute complete ML pipeline"""
        print("="*60)
        print("MACHINE LEARNING PIPELINE")
        print("="*60)
        
        self.prepare_data()
        self.train_isolation_forest()
        self.train_random_forest()
        self.train_gradient_boosting()
        self.print_summary()
        self.save_models(output_dir)
        
        return self.models, self.results

def main():
    data_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\data\processed\processed_flight_data.parquet"
    output_dir = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\models"
    
    ml_system = AnomalyDetectionSystem(data_path)
    ml_system.run_training(output_dir)
    
    print("\n[SUCCESS] ML training complete!")

if __name__ == "__main__":
    main()
