import pandas as pd
import sys

def combine_csv_files(csv1_path, csv2_path, output_path):
    """
    Combine two CSV files:
    - CSV1: Office data with Location Code as key
    - CSV2: Email, Role, Location Code data
    
    Creates a new CSV with all CSV1 columns plus role columns filled with emails
    """
    
    try:
        # Read the CSV files
        print("Reading CSV files...")
        offices_df = pd.read_csv(csv1_path)
        roles_df = pd.read_csv(csv2_path)
        
        # Display basic info about the files
        print(f"CSV1 (Offices): {len(offices_df)} rows, {len(offices_df.columns)} columns")
        print(f"CSV2 (Roles): {len(roles_df)} rows, {len(roles_df.columns)} columns")
        
        # Check if required columns exist
        if 'Location Code' not in offices_df.columns:
            raise ValueError("'Location Code' column not found in CSV1")
        
        required_cols = ['Email', 'Role', 'Location Code']
        for col in required_cols:
            if col not in roles_df.columns:
                raise ValueError(f"'{col}' column not found in CSV2")
        
        # Get unique roles to create columns
        unique_roles = sorted(roles_df['Role'].unique())
        print(f"Found roles: {unique_roles}")
        
        # Start with the offices dataframe
        result_df = offices_df.copy()
        
        # Add empty columns for each role
        for role in unique_roles:
            result_df[role] = ''
        
        # Fill in the role columns with email addresses
        print("Mapping emails to roles by location...")
        
        # Group roles by location code for efficient processing
        roles_by_location = roles_df.groupby('Location Code')
        
        for location_code, location_roles in roles_by_location:
            # Find the row in result_df with this location code
            location_mask = result_df['Location Code'] == location_code
            
            if location_mask.any():
                # For each role at this location, add the email
                for _, role_row in location_roles.iterrows():
                    role_name = role_row['Role']
                    email = role_row['Email']
                    
                    # Update the role column for this location
                    result_df.loc[location_mask, role_name] = email
        
        # Save the result
        result_df.to_csv(output_path, index=False)
        print(f"Combined CSV saved to: {output_path}")
        print(f"Output file has {len(result_df)} rows and {len(result_df.columns)} columns")
        
        # Show a preview of the result
        print("\nPreview of combined data:")
        print(result_df.head())
        
        return result_df
        
    except FileNotFoundError as e:
        print(f"Error: File not found - {e}")
        return None
    except Exception as e:
        print(f"Error: {e}")
        return None

def main():
    """
    Main function to run the CSV combiner
    """
    
    # You can modify these paths or make them command line arguments
    if len(sys.argv) == 4:
        csv1_path = sys.argv[1]
        csv2_path = sys.argv[2]
        output_path = sys.argv[3]
    else:
        # Default file names - modify as needed
        csv1_path = "offices.csv"          # CSV with office data
        csv2_path = "roles.csv"            # CSV with email, role, location data
        output_path = "combined_output.csv" # Output file
        
        print("Usage: python script.py <offices_csv> <roles_csv> <output_csv>")
        print(f"Using default files: {csv1_path}, {csv2_path} -> {output_path}")
    
    # Combine the files
    result = combine_csv_files(csv1_path, csv2_path, output_path)
    
    if result is not None:
        print("Process completed successfully!")
    else:
        print("Process failed. Please check the error messages above.")

if __name__ == "__main__":
    main()
