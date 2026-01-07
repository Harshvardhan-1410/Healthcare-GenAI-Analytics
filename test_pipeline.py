from src.pipeline import run_data_pipeline

processed_df = run_data_pipeline("data/raw/healthcare_data.csv")

print("Pipeline executed successfully")
print(processed_df.head())
