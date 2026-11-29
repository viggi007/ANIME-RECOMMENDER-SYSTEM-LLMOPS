# import pandas as pd

# class AnimeDataLoader:
#     def __init__(self,original_csv:str,processed_csv: str):
#         self.original_csv = original_csv
#         self.processed_csv = processed_csv

#     def load_and_process(self):
#         df = pd.read_csv(self.original_csv,encoding='utf-8',error_bad_lines =False).dropna()
        
#         required_cols = {'Name','Genres','sypnopsis'}

#         missing = required_cols - set(df.columns)

#         if missing:
#             raise ValueError("Missing column in csv files")


#         df[['combined_info']] = (
#             "Title: " + df["Name"] + "..Overview: " + df["sypnopsis"] + "Genres : " + df["Genres"]
#         )

#         df[['combined_info']].to_csv(self.processed_csv, index = False, encoding = 'utf-8')


#         return self.processed_csv




import pandas as pd

class AnimeDataLoader:
    def __init__(self, original_csv: str, processed_csv: str):
        self.original_csv = original_csv
        self.processed_csv = processed_csv

    def load_and_process(self):
        # Load CSV and skip malformed lines
        df = pd.read_csv(
            self.original_csv,
            encoding="utf-8",
            on_bad_lines="skip"
        ).dropna(subset=["Name", "Genres", "sypnopsis"])

        # Validate required columns
        required_cols = {"Name", "Genres", "sypnopsis"}
        missing = required_cols - set(df.columns)

        if missing:
            raise ValueError(
                f"Missing columns: {missing}. "
                f"Available columns: {list(df.columns)}"
            )

        # Combine anime information
        df["combined_info"] = (
            "Title: " + df["Name"].astype(str)
            + " | Overview: " + df["sypnopsis"].astype(str)
            + " | Genres: " + df["Genres"].astype(str)
        )

        # Save processed data
        df[["combined_info"]].to_csv(
            self.processed_csv,
            index=False,
            encoding="utf-8"
        )

        print(f"Processed {len(df)} anime records.")
        print(f"Saved processed data to: {self.processed_csv}")

        return self.processed_csv

