import pandas as pd

class EncodingCategorical:
    def __init__(self, df):
        self.df = df

    def show_categorical(self):
        print("\n🔠 Categorical Columns:\n")
        cat_cols = self.df.select_dtypes(include=['object']).columns
        print(list(cat_cols))
        return list(cat_cols)

    def one_hot_encode(self, column):
        try:
            if column not in self.df.columns:
                print("❌ Column not found!")
                return
            self.df = pd.get_dummies(self.df, columns=[column], drop_first=True)
            print(f"✅ One Hot Encoding applied on '{column}'.")
        except Exception as e:
            print(f"❌ Error: {e}")

    def show_dataset(self, n):
        print(self.df.head(n))
