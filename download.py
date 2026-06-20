import pandas as pd

class DownloadDataset:
    def __init__(self, dataset: pd.DataFrame):
        self.dataset = dataset

    def download_csv(self, filename: str):
        """
        Save the preprocessed dataset to a CSV file.
        :param filename: name of the file to save (must end with .csv)
        """
        try:
            if not filename.endswith(".csv"):
                raise ValueError("Filename must end with '.csv'")
            self.dataset.to_csv(filename, index=False)
            print(f"✅ Dataset successfully saved as {filename}")
        except Exception as e:
            print(f"❌ Error while saving file: {e}")

    def download_excel(self, filename: str):
        """
        Save the preprocessed dataset to an Excel file.
        :param filename: name of the file to save (must end with .xlsx)
        """
        try:
            if not filename.endswith(".xlsx"):
                raise ValueError("Filename must end with '.xlsx'")
            self.dataset.to_excel(filename, index=False)
            print(f"✅ Dataset successfully saved as {filename}")
        except Exception as e:
            print(f"❌ Error while saving file: {e}")
