#!/usr/bin/env python3
"""
Machine Learning Trainer
Self-training ML models without external APIs
"""

import numpy as np
import json
import pickle
import os
from datetime import datetime
from typing import Dict, List, Any, Optional, Tuple
from dataclasses import dataclass
import logging
from pathlib import Path

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

@dataclass
class ModelConfig:
    model_type: str
    input_size: int
    output_size: int
    hidden_layers: List[int]
    learning_rate: float
    activation: str = "relu"
    dropout: float = 0.2

@dataclass
class TrainingData:
    features: np.ndarray
    labels: np.ndarray
    metadata: Dict[str, Any]

class SimpleNeuralNetwork:
    """A simple neural network implementation"""
    
    def __init__(self, config: ModelConfig):
        self.config = config
        self.weights = []
        self.biases = []
        self.layers = [config.input_size] + config.hidden_layers + [config.output_size]
        self._initialize_weights()
    
    def _initialize_weights(self):
        """Initialize weights and biases"""
        for i in range(len(self.layers) - 1):
            # He initialization
            w = np.random.randn(self.layers[i + 1], self.layers[i]) * np.sqrt(2.0 / self.layers[i])
            b = np.zeros((self.layers[i + 1], 1))
            self.weights.append(w)
            self.biases.append(b)
    
    def _activation(self, x: np.ndarray, activation: str = "relu") -> np.ndarray:
        """Apply activation function"""
        if activation == "relu":
            return np.maximum(0, x)
        elif activation == "sigmoid":
            return 1 / (1 + np.exp(-x))
        elif activation == "tanh":
            return np.tanh(x)
        else:
            return x
    
    def _activation_derivative(self, x: np.ndarray, activation: str = "relu") -> np.ndarray:
        """Calculate activation derivative"""
        if activation == "relu":
            return np.where(x > 0, 1, 0)
        elif activation == "sigmoid":
            s = 1 / (1 + np.exp(-x))
            return s * (1 - s)
        elif activation == "tanh":
            return 1 - np.tanh(x) ** 2
        else:
            return np.ones_like(x)
    
    def forward(self, X: np.ndarray) -> Tuple[List[np.ndarray], List[np.ndarray]]:
        """Forward pass"""
        activations = [X]
        z_values = []
        
        for i in range(len(self.weights)):
            z = np.dot(self.weights[i], activations[-1]) + self.biases[i]
            z_values.append(z)
            
            if i == len(self.weights) - 1:
                # Output layer - no activation for regression, sigmoid for classification
                if self.config.output_size == 1:
                    activation = 1 / (1 + np.exp(-z))  # Sigmoid for binary classification
                else:
                    activation = z  # Linear for regression
            else:
                activation = self._activation(z, self.config.activation)
            
            activations.append(activation)
        
        return activations, z_values
    
    def backward(self, X: np.ndarray, y: np.ndarray, activations: List[np.ndarray], z_values: List[np.ndarray]) -> Tuple[List[np.ndarray], List[np.ndarray]]:
        """Backward pass"""
        m = X.shape[1]
        delta = activations[-1] - y
        
        weight_gradients = []
        bias_gradients = []
        
        for i in range(len(self.weights) - 1, -1, -1):
            weight_grad = np.dot(delta, activations[i].T) / m
            bias_grad = np.sum(delta, axis=1, keepdims=True) / m
            
            weight_gradients.insert(0, weight_grad)
            bias_gradients.insert(0, bias_grad)
            
            if i > 0:
                delta = np.dot(self.weights[i].T, delta) * self._activation_derivative(z_values[i-1], self.config.activation)
        
        return weight_gradients, bias_gradients
    
    def update_weights(self, weight_gradients: List[np.ndarray], bias_gradients: List[np.ndarray]):
        """Update weights and biases"""
        for i in range(len(self.weights)):
            self.weights[i] -= self.config.learning_rate * weight_gradients[i]
            self.biases[i] -= self.config.learning_rate * bias_gradients[i]
    
    def predict(self, X: np.ndarray) -> np.ndarray:
        """Make predictions"""
        activations, _ = self.forward(X)
        return activations[-1]
    
    def save_model(self, filepath: str):
        """Save model to file"""
        model_data = {
            "config": self.config,
            "weights": self.weights,
            "biases": self.biases,
            "layers": self.layers
        }
        
        with open(filepath, 'wb') as f:
            pickle.dump(model_data, f)
        
        logger.info(f"Model saved to {filepath}")
    
    @classmethod
    def load_model(cls, filepath: str) -> 'SimpleNeuralNetwork':
        """Load model from file"""
        with open(filepath, 'rb') as f:
            model_data = pickle.load(f)
        
        model = cls(model_data["config"])
        model.weights = model_data["weights"]
        model.biases = model_data["biases"]
        model.layers = model_data["layers"]
        
        logger.info(f"Model loaded from {filepath}")
        return model

class MLTrainer:
    """Machine Learning Trainer for self-training models"""
    
    def __init__(self, models_dir: str = "models"):
        self.models_dir = Path(models_dir)
        self.models_dir.mkdir(exist_ok=True)
        self.training_history = []
        self.current_model = None
    
    def create_model(self, config: ModelConfig) -> SimpleNeuralNetwork:
        """Create a new neural network model"""
        model = SimpleNeuralNetwork(config)
        self.current_model = model
        logger.info(f"Created new model: {config.model_type}")
        return model
    
    def prepare_training_data(self, raw_data: List[Dict]) -> TrainingData:
        """Prepare training data from raw data"""
        try:
            # Extract features and labels
            features = []
            labels = []
            
            for item in raw_data:
                # Extract features (assuming numeric data)
                feature_vector = []
                for key, value in item.items():
                    if key != "label" and isinstance(value, (int, float)):
                        feature_vector.append(float(value))
                
                if feature_vector:
                    features.append(feature_vector)
                    labels.append(float(item.get("label", 0)))
            
            # Convert to numpy arrays
            X = np.array(features).T
            y = np.array(labels).reshape(1, -1)
            
            metadata = {
                "num_samples": len(features),
                "num_features": len(features[0]) if features else 0,
                "prepared_at": datetime.now().isoformat()
            }
            
            return TrainingData(X, y, metadata)
        
        except Exception as e:
            logger.error(f"Error preparing training data: {e}")
            raise
    
    def train_model(self, model: SimpleNeuralNetwork, training_data: TrainingData, 
                   epochs: int = 100, batch_size: int = 32, validation_split: float = 0.2) -> Dict:
        """Train the model"""
        try:
            X, y = training_data.features, training_data.labels
            
            # Split into training and validation
            split_idx = int(X.shape[1] * (1 - validation_split))
            X_train, X_val = X[:, :split_idx], X[:, split_idx:]
            y_train, y_val = y[:, :split_idx], y[:, split_idx:]
            
            training_history = {
                "train_loss": [],
                "val_loss": [],
                "train_acc": [],
                "val_acc": []
            }
            
            for epoch in range(epochs):
                # Mini-batch training
                for i in range(0, X_train.shape[1], batch_size):
                    batch_X = X_train[:, i:i+batch_size]
                    batch_y = y_train[:, i:i+batch_size]
                    
                    # Forward pass
                    activations, z_values = model.forward(batch_X)
                    
                    # Backward pass
                    weight_gradients, bias_gradients = model.backward(batch_X, batch_y, activations, z_values)
                    
                    # Update weights
                    model.update_weights(weight_gradients, bias_gradients)
                
                # Calculate metrics
                if epoch % 10 == 0:
                    train_loss = self._calculate_loss(model.predict(X_train), y_train)
                    val_loss = self._calculate_loss(model.predict(X_val), y_val)
                    
                    train_acc = self._calculate_accuracy(model.predict(X_train), y_train)
                    val_acc = self._calculate_accuracy(model.predict(X_val), y_val)
                    
                    training_history["train_loss"].append(train_loss)
                    training_history["val_loss"].append(val_loss)
                    training_history["train_acc"].append(train_acc)
                    training_history["val_acc"].append(val_acc)
                    
                    logger.info(f"Epoch {epoch}: Train Loss={train_loss:.4f}, Val Loss={val_loss:.4f}, "
                              f"Train Acc={train_acc:.4f}, Val Acc={val_acc:.4f}")
            
            # Save training history
            self.training_history.append({
                "model_type": model.config.model_type,
                "training_data_size": training_data.metadata["num_samples"],
                "epochs": epochs,
                "final_train_loss": training_history["train_loss"][-1] if training_history["train_loss"] else 0,
                "final_val_loss": training_history["val_loss"][-1] if training_history["val_loss"] else 0,
                "training_history": training_history,
                "trained_at": datetime.now().isoformat()
            })
            
            return {
                "status": "success",
                "final_train_loss": training_history["train_loss"][-1] if training_history["train_loss"] else 0,
                "final_val_loss": training_history["val_loss"][-1] if training_history["val_loss"] else 0,
                "final_train_acc": training_history["train_acc"][-1] if training_history["train_acc"] else 0,
                "final_val_acc": training_history["val_acc"][-1] if training_history["val_acc"] else 0,
                "epochs_trained": epochs
            }
        
        except Exception as e:
            logger.error(f"Training error: {e}")
            return {"status": "error", "message": str(e)}
    
    def _calculate_loss(self, predictions: np.ndarray, targets: np.ndarray) -> float:
        """Calculate mean squared error loss"""
        return np.mean((predictions - targets) ** 2)
    
    def _calculate_accuracy(self, predictions: np.ndarray, targets: np.ndarray) -> float:
        """Calculate accuracy (for classification)"""
        if predictions.shape[0] == 1:  # Binary classification
            pred_classes = (predictions > 0.5).astype(int)
            return np.mean(pred_classes == targets)
        else:  # Multi-class classification
            pred_classes = np.argmax(predictions, axis=0)
            target_classes = np.argmax(targets, axis=0)
            return np.mean(pred_classes == target_classes)
    
    def save_model(self, model: SimpleNeuralNetwork, model_name: str):
        """Save trained model"""
        filepath = self.models_dir / f"{model_name}.pkl"
        model.save_model(str(filepath))
        
        # Save training history
        history_file = self.models_dir / f"{model_name}_history.json"
        with open(history_file, 'w') as f:
            json.dump(self.training_history, f, indent=2)
    
    def load_model(self, model_name: str) -> SimpleNeuralNetwork:
        """Load trained model"""
        filepath = self.models_dir / f"{model_name}.pkl"
        return SimpleNeuralNetwork.load_model(str(filepath))
    
    def generate_synthetic_data(self, num_samples: int = 1000, num_features: int = 5) -> TrainingData:
        """Generate synthetic training data"""
        try:
            # Generate random features
            features = np.random.randn(num_features, num_samples)
            
            # Generate labels based on a simple rule
            # For example: sum of features > threshold = 1, else = 0
            feature_sums = np.sum(features, axis=0)
            threshold = np.mean(feature_sums)
            labels = (feature_sums > threshold).astype(float).reshape(1, -1)
            
            metadata = {
                "num_samples": num_samples,
                "num_features": num_features,
                "generated_at": datetime.now().isoformat(),
                "data_type": "synthetic"
            }
            
            return TrainingData(features, labels, metadata)
        
        except Exception as e:
            logger.error(f"Error generating synthetic data: {e}")
            raise
    
    def auto_train(self, model_type: str = "classifier", data_size: int = 1000) -> Dict:
        """Automatically train a model with synthetic data"""
        try:
            # Generate synthetic data
            training_data = self.generate_synthetic_data(data_size, 5)
            
            # Create model configuration
            config = ModelConfig(
                model_type=model_type,
                input_size=5,
                output_size=1,
                hidden_layers=[10, 5],
                learning_rate=0.01,
                activation="relu"
            )
            
            # Create and train model
            model = self.create_model(config)
            training_result = self.train_model(model, training_data, epochs=50)
            
            if training_result["status"] == "success":
                # Save the model
                model_name = f"auto_trained_{model_type}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
                self.save_model(model, model_name)
                
                return {
                    "status": "success",
                    "model_name": model_name,
                    "training_result": training_result,
                    "data_size": data_size
                }
            else:
                return training_result
        
        except Exception as e:
            logger.error(f"Auto-training error: {e}")
            return {"status": "error", "message": str(e)}
    
    def get_training_history(self) -> List[Dict]:
        """Get training history"""
        return self.training_history
    
    def list_models(self) -> List[str]:
        """List all saved models"""
        model_files = list(self.models_dir.glob("*.pkl"))
        return [f.stem for f in model_files]

# Initialize the ML trainer
ml_trainer = MLTrainer() 