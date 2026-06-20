class DataImputation:
    def __init__(self, df):
        self.df = df

    def show_nulls(self):
        print("\n🚨 Null Values in Dataset:\n")
        print(self.df.isnull().sum())

    def remove_column(self, column):
        try:
            if column not in self.df.columns:
                print("❌ Column not found!")
                return
            self.df.drop(column, axis=1, inplace=True)
            print(f"✅ Column '{column}' removed.")
        except Exception as e:
            print(f"❌ Error: {e}")

    def fill_with_mean(self, column):
        try:
            self.df[column].fillna(self.df[column].mean(), inplace=True)
            print(f"✅ Null values in '{column}' filled with Mean.")
        except Exception as e:
            print(f"❌ Error: {e}")

    def fill_with_median(self, column):
        try:
            self.df[column].fillna(self.df[column].median(), inplace=True)
            print(f"✅ Null values in '{column}' filled with Median.")
        except Exception as e:
            print(f"❌ Error: {e}")

    def fill_with_mode(self, column):
        try:
            self.df[column].fillna(self.df[column].mode()[0], inplace=True)
            print(f"✅ Null values in '{column}' filled with Mode.")
        except Exception as e:
            print(f"❌ Error: {e}")

    def show_dataset(self, n):
        print(self.df.head(n))
