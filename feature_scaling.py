import pandas as pd

class FeatureScaling:
    def __init__(self, df):
        self.df = df

    def normalize(self, columns):
        """
        (x - min) / (max - min)
        """
        try:
            for col in columns:
                if col not in self.df.columns:
                    print(f"❌ Column '{col}' not found.")
                    continue
                if not pd.api.types.is_numeric_dtype(self.df[col]):
                    print(f"⚠️ Skipping '{col}' (not numeric).")
                    continue

                min_val = self.df[col].min()
                max_val = self.df[col].max()
                self.df[col] = (self.df[col] - min_val) / (max_val - min_val)
                print(f"✅ Normalized column '{col}' between [0,1].")
        except Exception as e:
            print(f"❌ Error: {e}")

    def normalize_all(self):
        """
        Normalizes all numeric columns in the dataset between 0 and 1
        """
        try:
            num_cols = self.df.select_dtypes(include=['number']).columns
            for col in num_cols:
                min_val = self.df[col].min()
                max_val = self.df[col].max()
                if min_val == max_val:  # avoid divide by zero
                    self.df[col] = 0
                else:
                    self.df[col] = (self.df[col] - min_val) / (max_val - min_val)
            print("✅ Normalized ALL numeric columns between [0,1].")
        except Exception as e:
            print(f"❌ Error: {e}")

    def standardize(self, columns):
        """
        (x - mean) / std
        """
        try:
            for col in columns:
                if col not in self.df.columns:
                    print(f"❌ Column '{col}' not found.")
                    continue
                if not pd.api.types.is_numeric_dtype(self.df[col]):
                    print(f"⚠️ Skipping '{col}' (not numeric).")
                    continue

                mean_val = self.df[col].mean()
                std_val = self.df[col].std()
                if std_val == 0:  # avoid divide by zero
                    self.df[col] = 0
                else:
                    self.df[col] = (self.df[col] - mean_val) / std_val
                print(f"✅ Standardized column '{col}' (mean=0, std=1).")
        except Exception as e:
            print(f"❌ Error: {e}")

    def show_dataset(self, n):
        print(self.df.head(n))
