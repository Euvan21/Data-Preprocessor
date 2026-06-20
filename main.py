import pandas as pd
from data_description import DataDescription
from data_imputation import DataImputation
from categorical import EncodingCategorical
from feature_scaling import FeatureScaling
from download import DownloadDataset


def main():
    file_path = input("Enter dataset path: ")
    try:
        df = pd.read_csv(file_path)
        print("✅ File loaded successfully!")
    except:
        print("❌ File not found. Please check the path.")
        return

    while True:
        print("\nTasks (Preprocessing) 👈")
        print("1. Data Description")
        print("2. Handling Null Values")
        print("3. Encoding Categorical Data")
        print("4. Feature Scaling of the Dataset")
        print("5. Download the modified dataset")
        print("What do you want to do? (Press -1 to exit): ")

        choice = input("Enter choice: ")

        if choice == "-1":
            break

        elif choice == "1":
            desc = DataDescription(df)
            while True:
                print("\nData Description Tasks 👈")
                print("1. Describe a specific Column")
                print("2. Show Properties of Each Column")
                print("3. Show the Dataset")
                print("What you want to do? (Press -1 to go back)")
                sub_choice = input("Enter choice: ")

                if sub_choice == "-1":
                    break
                elif sub_choice == "1":
                    col = input("Enter column name: ")
                    desc.describe_column(col)
                elif sub_choice == "2":
                    desc.describe_all()
                elif sub_choice == "3":
                    n = int(input("Enter number of rows: "))
                    desc.show_dataset(n)

        elif choice == "2":
            imp = DataImputation(df)
            while True:
                print("\nImputation Tasks 👈")
                print("1. Show number of Null Values")
                print("2. Remove Columns")
                print("3. Fill Null Values (with mean)")
                print("4. Fill Null Values (with median)")
                print("5. Fill Null Values (with mode)")
                print("6. Show the Dataset")
                print("What you want to do? (Press -1 to go back)")
                sub_choice = input("Enter choice: ")

                if sub_choice == "-1":
                    break
                elif sub_choice == "1":
                    imp.show_nulls()
                elif sub_choice == "2":
                    col = input("Enter column name to remove: ")
                    imp.remove_column(col)
                elif sub_choice == "3":
                    col = input("Enter column name: ")
                    imp.fill_with_mean(col)
                elif sub_choice == "4":
                    col = input("Enter column name: ")
                    imp.fill_with_median(col)
                elif sub_choice == "5":
                    col = input("Enter column name: ")
                    imp.fill_with_mode(col)
                elif sub_choice == "6":
                    n = int(input("Enter number of rows: "))
                    imp.show_dataset(n)

        elif choice == "3":
            enc = EncodingCategorical(df)
            while True:
                print("\nEncoding Tasks 👈")
                print("1. Show Categorical Columns")
                print("2. Performing One Hot encoding")
                print("3. Show the Dataset")
                print("What you want to do? (Press -1 to go back)")
                sub_choice = input("Enter choice: ")

                if sub_choice == "-1":
                    break
                elif sub_choice == "1":
                    enc.show_categorical()
                elif sub_choice == "2":
                    col = input("Enter column name: ")
                    enc.one_hot_encode(col)
                elif sub_choice == "3":
                    n = int(input("Enter number of rows: "))
                    enc.show_dataset(n)

        elif choice == "4":
            scaler = FeatureScaling(df)
            while True:
                print("\nFeature Scaling Tasks 👈")
                print("1. Perform Normalization")
                print("2. Perform Normalization (entire dataset)")
                print("3. Perform Standardization")
                print("4. Show the Dataset")
                print("What you want to do? (Press -1 to go back)")

                sub_choice = input("Enter choice: ")

                if sub_choice == "-1":
                    break
                elif sub_choice == "1":
                    cols = input("Enter column names (comma separated): ").split(",")
                    cols = [c.strip() for c in cols]
                    scaler.normalize(cols)
                elif sub_choice == "2":
                    scaler.normalize_all()
                elif sub_choice == "3":
                    cols = input("Enter column names (comma separated): ").split(",")
                    cols = [c.strip() for c in cols]
                    scaler.standardize(cols)
                elif sub_choice == "4":
                    n = int(input("Enter number of rows: "))
                    scaler.show_dataset(n)

        elif choice == "5":
            downloader = DownloadDataset(df)
            while True:
                print("\nDownload Tasks 👈")
                print("1. Download as CSV")
                print("2. Download as Excel")
                print("What you want to do? (Press -1 to go back)")
                sub_choice = input("Enter choice: ")

                if sub_choice == "-1":
                    break
                elif sub_choice == "1":
                    filename = input("Enter filename (must end with .csv): ")
                    downloader.download_csv(filename)
                elif sub_choice == "2":
                    filename = input("Enter filename (must end with .xlsx): ")
                    downloader.download_excel(filename)


if __name__ == "__main__":
    main()
