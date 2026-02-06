import pandas as pd

class dataProcessing:
    def filter_properties(input_file, output_file):
        # Load the data
        df = pd.read_csv(input_file)
        
        # Filter out entries where sq__ft is 0 to avoid division by zero
        df_valid = df[df['sq__ft'] > 0].copy()
        
        # Calculate price per foot for each property
        df_valid['price_per_foot'] = df_valid['price'] / df_valid['sq__ft']
        
        # Calculate global average price per foot
        avg_price_foot = df_valid['price_per_foot'].mean()
        print(f"Average price per foot: ${avg_price_foot:.2f}")
        
        # Filter properties below the average
        filtered_df = df_valid[df_valid['price_per_foot'] < avg_price_foot]
        
        # Save to a new CSV file
        filtered_df.to_csv(output_file, index=False)
        print(f"Filtered data saved to {output_file}")

if __name__ == "__main__":
    dataProcessing.filter_properties('Assignment python.csv', 'below_average_sales.csv')