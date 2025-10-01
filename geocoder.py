import pandas as pd
from geopy.geocoders import Nominatim
from geopy.extra.rate_limiter import RateLimiter
import time

def geocode_addresses(input_file, output_file):
    """
    Convert addresses to latitude and longitude coordinates.
    
    Parameters:
    - input_file: path to input Excel file
    - output_file: path to output Excel file
    """
    
    # Read the Excel file
    print(f"Reading {input_file}...")
    df = pd.read_excel(input_file)
    
    # Display column names to debug
    print(f"Columns found: {list(df.columns)}")
    
    # Try to find the correct column names (handle different formats)
    col_mapping = {}
    for col in df.columns:
        col_lower = col.lower().strip()
        if 'adresse' in col_lower or 'adress' in col_lower:
            col_mapping['address'] = col
        elif 'latitude' in col_lower or 'lat' in col_lower:
            col_mapping['latitude'] = col
        elif 'longitude' in col_lower or 'long' in col_lower or 'lng' in col_lower:
            col_mapping['longitude'] = col
        elif 'enregistrement' in col_lower or 'numero' in col_lower or 'id' in col_lower:
            col_mapping['id'] = col
    
    # Check if address column exists
    if 'address' not in col_mapping:
        print("\nError: Could not find address column!")
        print("Please specify the exact column name for addresses.")
        return
    
    # Create LATITUDE and LONGITUDE columns if they don't exist
    if 'latitude' not in col_mapping:
        df['LATITUDE'] = None
        col_mapping['latitude'] = 'LATITUDE'
    
    if 'longitude' not in col_mapping:
        df['LONGITUDE'] = None
        col_mapping['longitude'] = 'LONGITUDE'
    
    print(f"\nUsing columns:")
    print(f"  Address: {col_mapping['address']}")
    print(f"  Latitude: {col_mapping['latitude']}")
    print(f"  Longitude: {col_mapping['longitude']}")
    print()
    
    # Initialize geocoder
    geolocator = Nominatim(user_agent="address_geocoder")
    geocode = RateLimiter(geolocator.geocode, min_delay_seconds=1)
    
    print(f"Processing {len(df)} addresses...")
    
    # Function to get coordinates
    def get_coordinates(address):
        try:
            if pd.isna(address) or address == '':
                return None, None
            
            # Add France to improve accuracy
            full_address = f"{address}, France"
            location = geocode(full_address)
            
            if location:
                return location.latitude, location.longitude
            else:
                print(f"  Warning: Could not geocode '{address}'")
                return None, None
        except Exception as e:
            print(f"  Error geocoding '{address}': {e}")
            return None, None
    
    # Apply geocoding to each address
    for idx, row in df.iterrows():
        lat_col = col_mapping['latitude']
        lon_col = col_mapping['longitude']
        addr_col = col_mapping['address']
        
        if pd.isna(row[lat_col]) or pd.isna(row[lon_col]):
            address = row[addr_col]
            print(f"Geocoding ({idx+1}/{len(df)}): {address}")
            
            lat, lon = get_coordinates(address)
            df.at[idx, lat_col] = lat
            df.at[idx, lon_col] = lon
            
            time.sleep(1)  # Be respectful to the API
    
    # Save to Excel
    print(f"\nSaving results to {output_file}...")
    df.to_excel(output_file, index=False)
    
    # Print summary
    total = len(df)
    lat_col = col_mapping['latitude']
    lon_col = col_mapping['longitude']
    geocoded = df[[lat_col, lon_col]].notna().all(axis=1).sum()
    print(f"\nComplete! Geocoded {geocoded}/{total} addresses.")
    print(f"Results saved to: {output_file}")

# Usage example
if __name__ == "__main__":
    input_file = "org.xlsx"  # Your input file
    output_file = "addresses_with_coordinates.xlsx"  # Output file
    
    geocode_addresses(input_file, output_file)