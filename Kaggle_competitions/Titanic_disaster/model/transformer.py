# transformers.py
from sklearn.base import BaseEstimator, TransformerMixin
import pandas as pd

class FeatureDropper(BaseEstimator, TransformerMixin):
    def __init__(self, features_to_drop):
        self.features_to_drop = features_to_drop
        
    def fit(self, X, y=None):
        return self
        
    def transform(self, X):
        return X.drop(columns=self.features_to_drop, errors='ignore')

class DeckExtractor(BaseEstimator, TransformerMixin):
    def fit(self, X, y=None):
        return self
        
    def transform(self, X):
        X_copy = X.copy()
        # Ensure 'Cabin' exists before trying to extract from it
        if 'Cabin' in X_copy.columns:
            X_copy['Deck'] = X_copy['Cabin'].astype(str).str[0]
        return X_copy

def calculate_family_size(X):
    X_copy = X.copy()
    X_copy['FamilySize'] = X_copy['SibSp'] + X_copy['Parch'] + 1
    X_copy.drop(columns=['SibSp', 'Parch'], errors='ignore', inplace=True)
    return X_copy