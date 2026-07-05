"""
Unit Tests: Machine Learning Models (Phase 7)
Tests for ML model training and predictions
"""

import pytest
import joblib
import json
import numpy as np
from pathlib import Path
from sklearn.ensemble import IsolationForest, RandomForestClassifier, GradientBoostingClassifier

@pytest.mark.unit
@pytest.mark.ml
class TestMLModels:
    """Test ML model files and structure"""
    
    def test_isolation_forest_exists(self, project_paths):
        """Test Isolation Forest model file exists"""
        model_path = project_paths['models'] / 'isolation_forest.pkl'
        assert model_path.exists(), "Isolation Forest model not found"
    
    def test_random_forest_exists(self, project_paths):
        """Test Random Forest model file exists"""
        model_path = project_paths['models'] / 'random_forest.pkl'
        assert model_path.exists(), "Random Forest model not found"
    
    def test_gradient_boosting_exists(self, project_paths):
        """Test Gradient Boosting model file exists"""
        model_path = project_paths['models'] / 'gradient_boosting.pkl'
        assert model_path.exists(), "Gradient Boosting model not found"
    
    def test_model_results_exists(self, project_paths):
        """Test model results file exists"""
        results_path = project_paths['models'] / 'model_results.json'
        assert results_path.exists(), "Model results file not found"
    
    def test_model_results_structure(self, project_paths):
        """Test model results JSON structure"""
        results_path = project_paths['models'] / 'model_results.json'
        
        with open(results_path) as f:
            results = json.load(f)
        
        expected_models = ['Isolation Forest', 'Random Forest', 'Gradient Boosting']
        for model_name in expected_models:
            assert model_name in results
            assert 'accuracy' in results[model_name]
            assert 'precision' in results[model_name]
            assert 'recall' in results[model_name]
            assert 'f1_score' in results[model_name]
    
    def test_model_performance_threshold(self, project_paths):
        """Test that best model meets performance threshold"""
        results_path = project_paths['models'] / 'model_results.json'
        
        with open(results_path) as f:
            results = json.load(f)
        
        # Gradient Boosting should have > 90% accuracy
        gb_accuracy = results['Gradient Boosting']['accuracy']
        assert gb_accuracy > 0.90, f"Gradient Boosting accuracy {gb_accuracy} below threshold"
    
    def test_load_isolation_forest(self, project_paths):
        """Test loading Isolation Forest model"""
        model_path = project_paths['models'] / 'isolation_forest.pkl'
        model = joblib.load(model_path)
        
        assert isinstance(model, IsolationForest)
    
    def test_load_random_forest(self, project_paths):
        """Test loading Random Forest model"""
        model_path = project_paths['models'] / 'random_forest.pkl'
        model = joblib.load(model_path)
        
        assert isinstance(model, RandomForestClassifier)
    
    def test_load_gradient_boosting(self, project_paths):
        """Test loading Gradient Boosting model"""
        model_path = project_paths['models'] / 'gradient_boosting.pkl'
        model = joblib.load(model_path)
        
        assert isinstance(model, GradientBoostingClassifier)

@pytest.mark.unit
@pytest.mark.ml
class TestMLPredictions:
    """Test ML model predictions"""
    
    def test_gradient_boosting_prediction(self, project_paths, ml_test_features):
        """Test Gradient Boosting predictions"""
        model_path = project_paths['models'] / 'gradient_boosting.pkl'
        model = joblib.load(model_path)
        
        # Make prediction
        predictions = model.predict(ml_test_features)
        
        assert len(predictions) == len(ml_test_features)
        assert all(pred in [0, 1] for pred in predictions)
    
    def test_random_forest_prediction(self, project_paths, ml_test_features):
        """Test Random Forest predictions"""
        model_path = project_paths['models'] / 'random_forest.pkl'
        model = joblib.load(model_path)
        
        predictions = model.predict(ml_test_features)
        
        assert len(predictions) == len(ml_test_features)
        assert all(pred in [0, 1] for pred in predictions)
    
    def test_prediction_probabilities(self, project_paths, ml_test_features):
        """Test prediction probabilities"""
        model_path = project_paths['models'] / 'gradient_boosting.pkl'
        model = joblib.load(model_path)
        
        probabilities = model.predict_proba(ml_test_features)
        
        assert probabilities.shape == (len(ml_test_features), 2)
        assert np.allclose(probabilities.sum(axis=1), 1.0)
        assert np.all(probabilities >= 0) and np.all(probabilities <= 1)
    
    def test_model_consistency(self, project_paths, ml_test_features):
        """Test that model predictions are consistent"""
        model_path = project_paths['models'] / 'gradient_boosting.pkl'
        model = joblib.load(model_path)
        
        # Same input should give same output
        pred1 = model.predict(ml_test_features)
        pred2 = model.predict(ml_test_features)
        
        assert np.array_equal(pred1, pred2)

@pytest.mark.unit
@pytest.mark.ml
@pytest.mark.slow
class TestModelTraining:
    """Test model training process"""
    
    def test_train_simple_model(self, ml_test_features, ml_test_labels):
        """Test training a simple model"""
        from sklearn.ensemble import RandomForestClassifier
        
        model = RandomForestClassifier(n_estimators=10, random_state=42)
        model.fit(ml_test_features, ml_test_labels)
        
        accuracy = model.score(ml_test_features, ml_test_labels)
        assert accuracy > 0.5, "Model training failed"
    
    def test_model_overfitting_check(self, project_paths):
        """Test that model is not severely overfitting"""
        results_path = project_paths['models'] / 'model_results.json'
        
        with open(results_path) as f:
            results = json.load(f)
        
        # Check that precision and recall are balanced
        gb_results = results['Gradient Boosting']
        precision = gb_results['precision']
        recall = gb_results['recall']
        
        # Difference should not be too large
        diff = abs(precision - recall)
        assert diff < 0.3, f"Large precision-recall gap: {diff}"
