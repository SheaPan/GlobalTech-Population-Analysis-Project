### Import necessary packages
import pandas as pd

### Prepare data source as a function, then it can be used in other Python files instead of repeating coding

def prepare_data(filepath='source_code/data/population.csv'):
    # Step 1: read .csv file
    df_pop = pd.read_csv(filepath)

    # Step 2: check dataset structure
    print(df_pop.head(5))
    print(df_pop.columns.tolist())
    print(df_pop.info())
    # Observation:
    print('\nThe dataset is clean and well-structured. Column names are correctly formatted.\n'
      'Data types are appropriate')
    
    # Step 3: check missing and zero values
    zero_count=(df_pop['population'] == 0).sum()
    nan_count=df_pop['population'].isnull().sum()
    print(
        f"\nNote: The dataset contains {zero_count} population values equal to 0 and {nan_count} missing values (NaN).\n"
        f"Results may be affected and might not fully reflect the true population distribution."
        )
    
    # Step 4: sort table for future use
    df_pop.sort_values(by=['continent','country name','year'], inplace=True, ignore_index=True)
    print('\nDataset is ready for analysis.\n')
    return df_pop
