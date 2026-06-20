import pandas as pd

class DataDescription:
    def __init__(self, df):
        self.df = df

    def describe_all(self):
        try:
            print("\n📊 Dataset Properties:\n")
            print(self.df.describe(include='all'))
            print("\n📌 Data Types and Null Values:\n")
            print(self.df.dtypes)
            print("\n🚨 Null Values Count:\n")
            print(self.df.isnull().sum())
        except Exception as e:
            print(f"❌ Error: {e}")

    def describe_column(self, column):
        try:
            if column not in self.df.columns:
                print("❌ Column not found!")
                return

            if pd.api.types.is_numeric_dtype(self.df[column]):
                print(f"\n🔢 Properties of Numeric Column '{column}':\n")
                print(self.df[column].describe())
            else:
                print(f"\n🔠 Properties of Categorical Column '{column}':\n")
                print(f"Total Values: {self.df[column].count()}")
                print(f"Unique Values: {self.df[column].nunique()}")
        except Exception as e:
            print(f"❌ Error: {e}")

    def show_dataset(self, n):
        try:
            print(self.df.head(n))
        except Exception as e:
            print(f"❌ Error: {e}")
