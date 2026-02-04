import pandas as pd
import os
import sys

# Set encoding to utf-8 for console output
try:
    sys.stdout.reconfigure(encoding='utf-8')
except AttributeError:
    pass


# --- Step 1: Data Understanding ---
def load_and_inspect_data(filepath):
    print("--- Step 1: Data Understanding ---")
    if not os.path.exists(filepath):
        print(f"Error: File not found at {filepath}")
        return None
    
    try:
        df = pd.read_csv(filepath, index_col=0) # Assuming the first column might be an index or unnecessary
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return None
        
    print(f"Total rows: {df.shape[0]}, Total columns: {df.shape[1]}")
    print("\nColumns:")
    print(df.columns.tolist())
    
    print("\nMissing Values:")
    print(df.isnull().sum())
    
    print("\nDuplicates:", df.duplicated().sum())
    return df

# --- Step 2: Data Cleaning ---
def clean_data(df):
    print("\n--- Step 2: Data Cleaning ---")
    
    # Remove duplicates
    initial_rows = len(df)
    df = df.drop_duplicates()
    print(f"Removed {initial_rows - len(df)} duplicate rows.")
    
    # Handle missing values
    # For numeric streams/views, filling with 0 is often safe if data is missing, 
    # but dropping might be better if the track essentially doesn't exist on the platform.
    # Let's inspect rows with missing 'Stream' or 'Views'.
    # For this exercise, we will drop rows where BOTH Spotify and Youtube data are missing,
    # and fill others with 0 if it's just one platform missing (implies 0 streams?).
    # Actually, the user prompt says "0, median, or removal".
    # Let's drop rows where essential identifiers (Artist, Track) are missing.
    df = df.dropna(subset=['Artist', 'Track'])
    
    # Fill numeric NaNs with 0
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    df[numeric_cols] = df[numeric_cols].fillna(0)
    
    # Standardize column names
    # Remove special chars, lowercase, replace spaces with underscores (optional, but good for code)
    # Keeping them somewhat readable for the dashboard but maybe strip whitespace
    df.columns = df.columns.str.strip()
    
    print("Data cleaned. New shape:", df.shape)
    return df

# --- Step 3: EDA ---
def perform_eda(df):
    print("\n--- Step 3: Exploratory Data Analysis ---")
    total_tracks = len(df)
    total_artists = df['Artist'].nunique()
    total_spotify_streams = df['Stream'].sum()
    total_yt_views = df['Views'].sum()
    
    print(f"Total Tracks: {total_tracks}")
    print(f"Total Artists: {total_artists}")
    print(f"Total Spotify Streams: {total_spotify_streams:,.0f}")
    print(f"Total YouTube Views: {total_yt_views:,.0f}")
    
    avg_streams = df['Stream'].mean()
    avg_views = df['Views'].mean()
    print(f"Avg Streams per Track: {avg_streams:,.0f}")
    print(f"Avg Views per Track: {avg_views:,.0f}")
    
    return total_tracks, total_artists, total_spotify_streams, total_yt_views

# --- Step 4: Platform Comparison ---
def compare_platforms(df):
    print("\n--- Step 4: Platform Comparison ---")
    # Correlation
    correlation = df['Stream'].corr(df['Views'])
    print(f"Correlation between Spotify Streams and YouTube Views: {correlation:.4f}")
    
    # Identify strong on one, weak on other (using simple quartiles or ratios)
    # Ratio > 1 implies more Spotify, < 1 implies more YouTube (if normalized? No, scales differ)
    pass

# --- Step 5: Top Performers ---
def get_top_performers(df):
    print("\n--- Step 5: Top Performers ---")
    
    print("\nTop 10 Tracks by Spotify Streams:")
    print(df.nlargest(10, 'Stream')[['Artist', 'Track', 'Stream']])
    
    print("\nTop 10 Tracks by YouTube Views:")
    print(df.nlargest(10, 'Views')[['Artist', 'Track', 'Views']])
    
    # Top artists by combined performance
    # Summing Streams and Views (assuming 1 Stream ~ 1 View for rough "popularity" or keep separate)
    # Let's simple sum them for "Total Reach"
    artist_stats = df.groupby('Artist')[['Stream', 'Views']].sum()
    artist_stats['Total_Reach'] = artist_stats['Stream'] + artist_stats['Views']
    
    print("\nTop 10 Artists by Combined Reach:")
    print(artist_stats.nlargest(10, 'Total_Reach'))

if __name__ == "__main__":
    # Use relative path for portability
    file_path = "Spotify_Youtube.csv"
    df = load_and_inspect_data(file_path)
    if df is not None:
        df = clean_data(df)
        perform_eda(df)
        compare_platforms(df)
        get_top_performers(df)
