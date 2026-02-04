import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import os

# --- Page Config ---
st.set_page_config(page_title="Spotify vs YouTube Analysis", layout="wide", page_icon="🎵")

# --- Data Loading & Cleaning (Cached) ---
@st.cache_data
def load_data():
    # Use relative path
    filepath = "Spotify_Youtube.csv"
    if not os.path.exists(filepath):
        st.error(f"File not found: {filepath}")
        return None
    
    try:
        df = pd.read_csv(filepath, index_col=0)
    except Exception as e:
        df = pd.read_csv(filepath) # Fallback if index missing
        
    # --- Cleaning ---
    df = df.drop_duplicates()
    df = df.dropna(subset=['Artist', 'Track'])
    
    # Fill numeric NaNs with 0
    numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns
    df[numeric_cols] = df[numeric_cols].fillna(0)
    
    # Calculate combined reach for ease of use
    if 'Stream' in df.columns and 'Views' in df.columns:
        df['Total_Reach'] = df['Stream'] + df['Views']
    
    return df

df = load_data()

# --- Title & Intro ---
st.title("🎵 Spotify vs YouTube Data Analysis")
st.markdown("Compare artist performance, streams, and views across the two biggest music platforms.")

if df is not None:
    # --- Sidebar Filters ---
    st.sidebar.header("Filters")
    
    # Artist Filter
    all_artists = sorted(df['Artist'].unique().tolist())
    selected_artist = st.sidebar.multiselect("Select Artist(s)", all_artists)
    
    # Filter Logic
    if selected_artist:
        filtered_df = df[df['Artist'].isin(selected_artist)]
    else:
        filtered_df = df
        
    # --- KPIs ---
    st.subheader("Key Performance Indicators")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("Total Tracks", f"{len(filtered_df):,}")
    with col2:
        st.metric("Total Artists", f"{filtered_df['Artist'].nunique():,}")
    with col3:
        st.metric("Total Spotify Streams", f"{filtered_df['Stream'].sum():,.0f}")
    with col4:
        st.metric("Total YouTube Views", f"{filtered_df['Views'].sum():,.0f}")

    st.markdown("---")

    # --- Tabs ---
    tab1, tab2, tab3 = st.tabs(["Overview & Distributions", "Top Charts", "Relationship Analysis"])

    # --- Tab 1: Overview ---
    with tab1:
        st.subheader("Platform Distributions")
        
        col_d1, col_d2 = st.columns(2)
        
        with col_d1:
            fig_hist_stream = px.histogram(filtered_df, x="Stream", nbins=50, title="Distribution of Spotify Streams", color_discrete_sequence=['#1DB954'])
            st.plotly_chart(fig_hist_stream, use_container_width=True)
            
        with col_d2:
            fig_hist_views = px.histogram(filtered_df, x="Views", nbins=50, title="Distribution of YouTube Views", color_discrete_sequence=['#FF0000'])
            st.plotly_chart(fig_hist_views, use_container_width=True)
            
        st.info("💡 Note: Distributions are often highly skewed, with a few 'mega-hits' having exponentially more views/streams than the average.")

    # --- Tab 2: Top Charts ---
    with tab2:
        col_t1, col_t2 = st.columns(2)
        
        with col_t1:
            st.subheader("Top 10 Tracks (Spotify)")
            top_spotify = filtered_df.nlargest(10, 'Stream')
            fig_bar_spotify = px.bar(top_spotify, x='Stream', y='Track', orientation='h', color='Stream', 
                                     color_continuous_scale='Greens', title="Most Streamed Tracks",
                                     hover_data=['Artist'])
            fig_bar_spotify.update_layout(yaxis={'categoryorder':'total ascending'})
            st.plotly_chart(fig_bar_spotify, use_container_width=True)
            
        with col_t2:
            st.subheader("Top 10 Tracks (YouTube)")
            top_youtube = filtered_df.nlargest(10, 'Views')
            fig_bar_yt = px.bar(top_youtube, x='Views', y='Track', orientation='h', color='Views', 
                                color_continuous_scale='Reds', title="Most Viewed Tracks",
                                hover_data=['Artist'])
            fig_bar_yt.update_layout(yaxis={'categoryorder':'total ascending'})
            st.plotly_chart(fig_bar_yt, use_container_width=True)
            
        # Top Artists Combined
        st.subheader("Top 10 Artists (Combined Reach)")
        top_artists = filtered_df.groupby('Artist')['Total_Reach'].sum().nlargest(10).reset_index()
        fig_art = px.bar(top_artists, x='Total_Reach', y='Artist', orientation='h', title="Top Artists by Combined Reach",
                         color='Total_Reach', color_continuous_scale='Portland')
        fig_art.update_layout(yaxis={'categoryorder':'total ascending'})
        st.plotly_chart(fig_art, use_container_width=True)

    # --- Tab 3: Relationship ---
    with tab3:
        st.subheader("Spotify Streams vs. YouTube Views")
        
        # Scatter Plot
        # Using log scale might be better but linear is easier to understand initially
        fig_scatter = px.scatter(
            filtered_df, 
            x='Views', 
            y='Stream', 
            hover_name='Track',
            hover_data=['Artist'],
            color='Artist' if len(filtered_df['Artist'].unique()) <= 20 else None, # Only color by artist if few selected
            title="Correlation: Views vs Streams",
            opacity=0.6
        )
        st.plotly_chart(fig_scatter, use_container_width=True)
        
        # Correlation
        corr = filtered_df['Stream'].corr(filtered_df['Views'])
        st.metric("Correlation Coefficient", f"{corr:.4f}")
        
        if corr > 0.7:
             st.success("Strong positive correlation: Popularity on one platform strongly predicts popularity on the other.")
        elif corr > 0.4:
             st.warning("Moderate correlation: There is some relationship, but platform audiences differ.")
        else:
             st.error("Weak correlation: Success on YouTube does not guarantee success on Spotify.")

    # --- Insights Summary ---
    st.markdown("---")
    st.subheader("📝 Insights Summary")
    st.markdown("""
    - **Platform Dominance**: Use the 'Top Charts' tab to see if the top tracks differ between platforms. Often, music videos (YouTube) drive different viral hits compared to audio-streaming (Spotify).
    - **Artist performance**: Filter by specific artists to benchmark them against the global average.
    - **Outliers**: Check the Scatter Plot for tracks that are huge on one platform but average on the other (points far from the diagonal).
    """)

else:
    st.warning("Please ensure 'Spotify_Youtube.csv' is in 'd:/New Project/'.")
