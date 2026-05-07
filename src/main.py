import pandas as pd
import os

# Get the base directory and data folder path
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, 'data')

def run_analysis():
    try:
        print("Starting data analysis...")

        # 2. Load Excel Files
        # Using the specific files for performance and location
        path_spg = os.path.join(DATA_DIR, 'rcd_acc_spg1.xlsx')
        path_loc = os.path.join(DATA_DIR, 'rcd_location.xlsx')

        print(f"Reading: {os.path.basename(path_spg)}")
        df_ratings = pd.read_excel(path_spg)
        
        print(f"Reading: {os.path.basename(path_loc)}")
        df_location = pd.read_excel(path_loc)

        # 3. Header Normalization
        # Standardizing headers to lowercase and removing whitespaces
        df_ratings.columns = df_ratings.columns.str.strip().str.lower()
        df_location.columns = df_location.columns.str.strip().str.lower()

        # 4. Data Merge
        # Merging datasets using the primary key (School Code)
        key_col = df_ratings.columns[0]
        df_final = pd.merge(df_ratings, df_location, on=key_col)

        # 5. Dynamic Column Selection
        # Finding relevant columns using keywords to ensure robustness
        col_name = [c for c in df_final.columns if 'school_name' in c or 'name' in c][0]
        col_score = [c for c in df_final.columns if 'spg_score' in c or 'score' in c][0]
        col_city = [c for c in df_final.columns if 'city' in c or 'location' in c][0]

        # 6. Results Processing
        # Filtering and sorting to get the top performers
        df_ranking = df_final[[col_name, col_city, col_score]].copy()
        df_ranking.columns = ['School Name', 'City', 'Score']
        
        # Convert Score to numeric and drop missing values
        df_ranking['Score'] = pd.to_numeric(df_ranking['Score'], errors='coerce')
        top_10 = df_ranking.sort_values(by='Score', ascending=False).dropna().head(10)

        # 7. Console Output
        print("\n" + "="*50)
        print("TOP 10 SCHOOLS IN NORTH CAROLINA")
        print("="*50)
        print(top_10.to_string(index=False))
        print("="*50)

        # 8. Export Report
        # Save the processed data for auditing or reporting purposes
        output_path = os.path.join(DATA_DIR, 'nc_schools_report_2024.xlsx')
        top_10.to_excel(output_path, index=False)
        print(f"\nReport successfully saved at: {output_path}")

    except Exception as e:
        print(f"\nError during execution: {e}")
        print("Tip: Verify that the Excel files in the 'data' folder are named correctly.")

if __name__ == "__main__":
    run_analysis()