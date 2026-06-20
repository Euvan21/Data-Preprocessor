import pandas as pd

class Imputation:
    def __init__(self, df):
        self.df = df

    def apply(self):
        print("\nHandling NULL values...")
        self.df = self.df.fillna(self.df.mean(numeric_only=True))  # Simple rule
        return self.df
