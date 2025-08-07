import os
import json
import logging
import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
from transformers import (
    AutoTokenizer, AutoModelForCausalLM, TrainingArguments, Trainer,
    DataCollatorForLanguageModeling, TextDataset, LineByLineTextDataset
)
from datasets import Dataset
import numpy as np
from typing import Dict, List, Optional, Tuple
from datetime import datetime
import pandas as pd
from sklearn.model_selection import train_test_split
import wandb
from tqdm import tqdm

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class InterviewDataset(Dataset):
    """Custom dataset for interview training data"""
    
    def __init__(self, texts: List[str], tokenizer, max_length: int = 512):
        self.texts = texts
        self.tokenizer = tokenizer
        self.max_length = max_length
    
    def __len__(self):
        return len(self.texts)
    
    def __getitem__(self, idx):
        text = self.texts[idx]
        encoding = self.tokenizer(
            text,
            truncation=True,
            padding='max_length',
            max_length=self.max_length,
            return_tensors='pt'
        )
        return {
            'input_ids': encoding['input_ids'].flatten(),
            'attention_mask': encoding['attention_mask'].flatten()
        }

class CustomLLMTrainer:
    """
    Custom LLM Training System for Interview AI:
    - Fine-tune existing models on interview data
    - Train domain-specific models
    - Continuous learning from new data
    - Model evaluation and comparison
    """
    
    def __init__(self, config: Dict = None):
        self.config = config or {}
        self.model_path = self.config.get('model_path', 'models/custom_llm')
        self.base_model = self.config.get('base_model', 'microsoft/DialoGPT-medium')
        self.tokenizer = None
        self.model = None
        self.training_history = []
        
        # Create model directory
        os.makedirs(self.model_path, exist_ok=True)
        os.makedirs('data/training', exist_ok=True)
        os.makedirs('data/evaluation', exist_ok=True)
    
    def initialize_model(self):
        """Initialize the base model and tokenizer"""
        try:
            logger.info(f"Loading base model: {self.base_model}")
            
            # Load tokenizer
            self.tokenizer = AutoTokenizer.from_pretrained(self.base_model)
            
            # Add special tokens for interview domain
            special_tokens = {
                'additional_special_tokens': [
                    '[INTERVIEWER]', '[CANDIDATE]', '[QUESTION]', '[ANSWER]',
                    '[TECHNICAL]', '[BEHAVIORAL]', '[FEEDBACK]', '[SCORE]',
                    '[CONFIDENCE]', '[EMOTION]', '[SKILL]', '[EXPERIENCE]'
                ]
            }
            self.tokenizer.add_special_tokens(special_tokens)
            
            # Load model
            self.model = AutoModelForCausalLM.from_pretrained(self.base_model)
            self.model.resize_token_embeddings(len(self.tokenizer))
            
            logger.info("Model initialized successfully")
            
        except Exception as e:
            logger.error(f"Error initializing model: {e}")
            raise
    
    def prepare_training_data(self, interview_data: List[Dict]) -> List[str]:
        """Prepare training data from interview conversations"""
        training_texts = []
        
        for interview in interview_data:
            # Format interview as training text
            formatted_text = self._format_interview_for_training(interview)
            training_texts.append(formatted_text)
        
        return training_texts
    
    def _format_interview_for_training(self, interview: Dict) -> str:
        """Format interview data for training"""
        conversation = interview.get('conversation', [])
        job_info = interview.get('job_info', {})
        candidate_info = interview.get('candidate_info', {})
        
        # Create context
        context = f"[INTERVIEW] Job: {job_info.get('title', 'Unknown')} "
        context += f"Company: {job_info.get('company', 'Unknown')} "
        context += f"Candidate: {candidate_info.get('name', 'Unknown')}\n"
        
        # Format conversation
        formatted_conversation = []
        for turn in conversation:
            speaker = turn.get('speaker', 'unknown')
            text = turn.get('text', '')
            
            if speaker == 'interviewer':
                formatted_conversation.append(f"[INTERVIEWER] {text}")
            elif speaker == 'candidate':
                formatted_conversation.append(f"[CANDIDATE] {text}")
        
        # Add evaluation data
        evaluation = interview.get('evaluation', {})
        if evaluation:
            score = evaluation.get('score', 0)
            confidence = evaluation.get('confidence', 0)
            feedback = evaluation.get('feedback', '')
            
            formatted_conversation.append(f"[SCORE] {score}")
            formatted_conversation.append(f"[CONFIDENCE] {confidence}")
            formatted_conversation.append(f"[FEEDBACK] {feedback}")
        
        return context + "\n".join(formatted_conversation)
    
    def create_training_dataset(self, training_texts: List[str], 
                              test_size: float = 0.2) -> Tuple[Dataset, Dataset]:
        """Create training and validation datasets"""
        try:
            # Split data
            train_texts, val_texts = train_test_split(
                training_texts, test_size=test_size, random_state=42
            )
            
            # Create datasets
            train_dataset = InterviewDataset(train_texts, self.tokenizer)
            val_dataset = InterviewDataset(val_texts, self.tokenizer)
            
            logger.info(f"Created datasets - Train: {len(train_dataset)}, Val: {len(val_dataset)}")
            
            return train_dataset, val_dataset
            
        except Exception as e:
            logger.error(f"Error creating training dataset: {e}")
            raise
    
    def train_model(self, train_dataset: Dataset, val_dataset: Dataset,
                   training_args: Dict = None) -> Dict:
        """Train the custom LLM model"""
        try:
            # Default training arguments
            default_args = {
                'output_dir': self.model_path,
                'num_train_epochs': 3,
                'per_device_train_batch_size': 4,
                'per_device_eval_batch_size': 4,
                'warmup_steps': 500,
                'weight_decay': 0.01,
                'logging_dir': f"{self.model_path}/logs",
                'logging_steps': 100,
                'save_steps': 1000,
                'eval_steps': 1000,
                'evaluation_strategy': 'steps',
                'save_strategy': 'steps',
                'load_best_model_at_end': True,
                'metric_for_best_model': 'eval_loss',
                'greater_is_better': False,
                'report_to': 'wandb' if self.config.get('use_wandb', False) else None
            }
            
            # Update with provided arguments
            if training_args:
                default_args.update(training_args)
            
            # Create training arguments
            training_arguments = TrainingArguments(**default_args)
            
            # Create data collator
            data_collator = DataCollatorForLanguageModeling(
                tokenizer=self.tokenizer,
                mlm=False
            )
            
            # Create trainer
            trainer = Trainer(
                model=self.model,
                args=training_arguments,
                data_collator=data_collator,
                train_dataset=train_dataset,
                eval_dataset=val_dataset,
            )
            
            # Start training
            logger.info("Starting model training...")
            training_result = trainer.train()
            
            # Save model and tokenizer
            trainer.save_model()
            self.tokenizer.save_pretrained(self.model_path)
            
            # Record training history
            training_info = {
                'timestamp': datetime.now().isoformat(),
                'base_model': self.base_model,
                'training_args': default_args,
                'training_loss': training_result.training_loss,
                'eval_loss': training_result.eval_loss if hasattr(training_result, 'eval_loss') else None,
                'model_path': self.model_path
            }
            self.training_history.append(training_info)
            
            # Save training history
            self._save_training_history()
            
            logger.info("Model training completed successfully")
            return training_info
            
        except Exception as e:
            logger.error(f"Error during model training: {e}")
            raise
    
    def _save_training_history(self):
        """Save training history to file"""
        history_file = os.path.join(self.model_path, 'training_history.json')
        with open(history_file, 'w') as f:
            json.dump(self.training_history, f, indent=2)
    
    def generate_response(self, prompt: str, max_length: int = 100,
                         temperature: float = 0.7) -> str:
        """Generate response using the trained model"""
        try:
            if self.model is None or self.tokenizer is None:
                raise ValueError("Model not initialized. Call initialize_model() first.")
            
            # Encode prompt
            inputs = self.tokenizer.encode(prompt, return_tensors='pt')
            
            # Generate response
            with torch.no_grad():
                outputs = self.model.generate(
                    inputs,
                    max_length=max_length,
                    temperature=temperature,
                    do_sample=True,
                    pad_token_id=self.tokenizer.eos_token_id
                )
            
            # Decode response
            response = self.tokenizer.decode(outputs[0], skip_special_tokens=True)
            
            # Remove the original prompt from response
            response = response[len(prompt):].strip()
            
            return response
            
        except Exception as e:
            logger.error(f"Error generating response: {e}")
            return ""
    
    def evaluate_model(self, test_data: List[Dict]) -> Dict:
        """Evaluate the trained model on test data"""
        try:
            evaluation_results = {
                'total_samples': len(test_data),
                'correct_responses': 0,
                'response_quality': [],
                'relevance_scores': [],
                'fluency_scores': []
            }
            
            for sample in test_data:
                prompt = sample.get('prompt', '')
                expected_response = sample.get('expected_response', '')
                
                # Generate response
                generated_response = self.generate_response(prompt)
                
                # Evaluate response quality
                quality_score = self._evaluate_response_quality(
                    generated_response, expected_response
                )
                evaluation_results['response_quality'].append(quality_score)
                
                # Evaluate relevance
                relevance_score = self._evaluate_relevance(
                    generated_response, prompt
                )
                evaluation_results['relevance_scores'].append(relevance_score)
                
                # Evaluate fluency
                fluency_score = self._evaluate_fluency(generated_response)
                evaluation_results['fluency_scores'].append(fluency_score)
                
                # Check if response is correct (simple exact match for now)
                if generated_response.lower() == expected_response.lower():
                    evaluation_results['correct_responses'] += 1
            
            # Calculate average scores
            evaluation_results['avg_quality'] = np.mean(evaluation_results['response_quality'])
            evaluation_results['avg_relevance'] = np.mean(evaluation_results['relevance_scores'])
            evaluation_results['avg_fluency'] = np.mean(evaluation_results['fluency_scores'])
            evaluation_results['accuracy'] = (
                evaluation_results['correct_responses'] / evaluation_results['total_samples']
            )
            
            return evaluation_results
            
        except Exception as e:
            logger.error(f"Error evaluating model: {e}")
            return {}
    
    def _evaluate_response_quality(self, generated: str, expected: str) -> float:
        """Evaluate the quality of generated response compared to expected"""
        # Simple evaluation based on word overlap
        generated_words = set(generated.lower().split())
        expected_words = set(expected.lower().split())
        
        if not expected_words:
            return 0.0
        
        overlap = len(generated_words.intersection(expected_words))
        return overlap / len(expected_words)
    
    def _evaluate_relevance(self, response: str, prompt: str) -> float:
        """Evaluate relevance of response to prompt"""
        # Simple keyword matching
        prompt_keywords = set(prompt.lower().split())
        response_keywords = set(response.lower().split())
        
        if not prompt_keywords:
            return 0.0
        
        overlap = len(prompt_keywords.intersection(response_keywords))
        return overlap / len(prompt_keywords)
    
    def _evaluate_fluency(self, response: str) -> float:
        """Evaluate fluency of the response"""
        # Simple fluency metrics
        words = response.split()
        if not words:
            return 0.0
        
        # Average word length
        avg_word_length = np.mean([len(word) for word in words])
        
        # Sentence structure (simple heuristic)
        sentence_count = response.count('.') + response.count('!') + response.count('?')
        if sentence_count == 0:
            sentence_count = 1
        
        avg_sentence_length = len(words) / sentence_count
        
        # Normalize scores
        fluency_score = min(avg_word_length / 10.0 + avg_sentence_length / 20.0, 1.0)
        
        return fluency_score
    
    def load_model(self, model_path: str = None):
        """Load a trained model"""
        try:
            path = model_path or self.model_path
            
            if not os.path.exists(path):
                raise FileNotFoundError(f"Model path not found: {path}")
            
            self.tokenizer = AutoTokenizer.from_pretrained(path)
            self.model = AutoModelForCausalLM.from_pretrained(path)
            
            logger.info(f"Model loaded from: {path}")
            
        except Exception as e:
            logger.error(f"Error loading model: {e}")
            raise
    
    def create_interview_prompt(self, job_info: Dict, candidate_info: Dict,
                              question_type: str = 'technical') -> str:
        """Create a prompt for interview question generation"""
        job_title = job_info.get('title', 'Software Engineer')
        company = job_info.get('company', 'Tech Company')
        candidate_name = candidate_info.get('name', 'Candidate')
        
        prompt = f"[INTERVIEW] Job: {job_title} at {company}\n"
        prompt += f"[CANDIDATE] {candidate_name}\n"
        prompt += f"[QUESTION] Generate a {question_type} interview question:"
        
        return prompt
    
    def generate_interview_question(self, job_info: Dict, candidate_info: Dict,
                                  question_type: str = 'technical') -> str:
        """Generate an interview question using the trained model"""
        prompt = self.create_interview_prompt(job_info, candidate_info, question_type)
        response = self.generate_response(prompt, max_length=150, temperature=0.8)
        return response
    
    def fine_tune_on_new_data(self, new_interview_data: List[Dict],
                             epochs: int = 1) -> Dict:
        """Fine-tune the model on new interview data"""
        try:
            # Prepare new training data
            new_training_texts = self.prepare_training_data(new_interview_data)
            
            # Create dataset
            train_dataset, val_dataset = self.create_training_dataset(new_training_texts)
            
            # Fine-tune with fewer epochs
            training_args = {
                'num_train_epochs': epochs,
                'learning_rate': 1e-5,  # Lower learning rate for fine-tuning
                'warmup_steps': 100
            }
            
            # Train model
            training_result = self.train_model(train_dataset, val_dataset, training_args)
            
            logger.info("Fine-tuning completed successfully")
            return training_result
            
        except Exception as e:
            logger.error(f"Error during fine-tuning: {e}")
            raise
    
    def export_model(self, export_path: str):
        """Export the trained model for deployment"""
        try:
            if self.model is None or self.tokenizer is None:
                raise ValueError("Model not loaded")
            
            # Create export directory
            os.makedirs(export_path, exist_ok=True)
            
            # Save model and tokenizer
            self.model.save_pretrained(export_path)
            self.tokenizer.save_pretrained(export_path)
            
            # Save model configuration
            config = {
                'base_model': self.base_model,
                'training_history': self.training_history,
                'export_timestamp': datetime.now().isoformat(),
                'model_info': {
                    'vocab_size': self.tokenizer.vocab_size,
                    'max_length': self.tokenizer.model_max_length
                }
            }
            
            config_file = os.path.join(export_path, 'model_config.json')
            with open(config_file, 'w') as f:
                json.dump(config, f, indent=2)
            
            logger.info(f"Model exported to: {export_path}")
            
        except Exception as e:
            logger.error(f"Error exporting model: {e}")
            raise
    
    def get_model_info(self) -> Dict:
        """Get information about the current model"""
        if self.model is None:
            return {'status': 'not_loaded'}
        
        return {
            'status': 'loaded',
            'base_model': self.base_model,
            'model_path': self.model_path,
            'vocab_size': self.tokenizer.vocab_size if self.tokenizer else None,
            'training_history': self.training_history,
            'total_parameters': sum(p.numel() for p in self.model.parameters()),
            'trainable_parameters': sum(p.numel() for p in self.model.parameters() if p.requires_grad)
        } 