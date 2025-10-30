import numpy as np
from collections import Counter
import pandas as pd
import re


class featureExtractor(): 
    def extract_text_features(self,text):
        words = text.split()
        word_count = len(words)
        lengths = np.mean([len(word) for word in words ])
        punctuation_count = len(re.findall(r'[.,!?:;]', text))
        unique_words = len(set(words)) / word_count

        return {
            'word_count': word_count,
            'average_length': lengths,
            'punctuation_count': punctuation_count,
            'unique_ratio': unique_words 
        }

    def extract_numeric_features(self, values):
        """Extract statistical features from numeric data"""

        mean = np.mean(values)
        std = np.std(values)
        min_val = np.min(values)
        max_val = np.max(values)
        median = np.median(values)

        # Ratios and ranges
        range_val = max_val - min_val
        coefficient_of_variation = std / mean if mean != 0 else 0
    
    # Rolling statistics (last 3 values if available)
        if len(values) >= 3:
            rolling_mean = np.mean(values[-3:])
        else:
            rolling_mean = mean
        
        return {
            'mean': mean,
            'std': std,
            'min': min_val,
            'max': max_val,
            'median': median,
            'range': range_val,
            'cv': coefficient_of_variation,
            'rolling_mean': rolling_mean
        }
    
    def extract_time_features(self, datetime_obj): 
        hour = datetime_obj.hour
        day_of_week = datetime_obj.dayofweek
        day = datetime_obj.day
        month = datetime_obj.month
        is_weekend = 1 if day_of_week >= 5 else 0
        
        return {
            'hour': hour,
            'day_of_week': day_of_week,
            'day': day,
            'month': month,
            'is_weekend': is_weekend
        }

    def encode_categorical (self, categories):
        """Converting categories to binary columns"""

        unique_categories = list (set(categories))
        encoded = {}

        for category in unique_categories:
            # If the category matches the tag than put 1, else go for zero
            encoded[category] = [1 if cat == category else 0 for cat in categories]

        return encoded
    
    def calculate_correlation(self, feature_matrix):
        correlation_matrix = np.corrcoef(feature_matrix, rowar = False)
