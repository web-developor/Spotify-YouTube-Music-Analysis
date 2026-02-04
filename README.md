# 🎵 Spotify vs YouTube Data Analysis & Dashboard

![Python](https://img.shields.io/badge/Python-3.9%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.28%2B-ff4b4b)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458)
![Status](https://img.shields.io/badge/Status-Completed-success)

## 📌 Overview

This project provides an interactive data analysis dashboard comparing the performance of music artists across **Spotify** and **YouTube**. 
By analyzing a dataset of over 20,000 tracks, we uncover insights into platform engagement, viral hits, and cross-platform consistency.

The project consists of:
- **Data Pipeline**: Automated cleaning and processing of raw metrics.
- **Exploratory Analysis**: Statistical breakdown of streams, views, and artist performance.
- **Interactive Dashboard**: A user-friendly web app built with Streamlit to visualize key metrics.

## 🚀 Features

- **📊 Comparative Analysis**: Side-by-side comparison of Spotify Streams vs. YouTube Views.
- **🏆 Top Charts**: Dynamic rankings of Top 10 Tracks and Artists by platform.
- **🔍 Deep Dives**: Scatter plots to identify "Viral" (High Views, Low Streams) vs "Core" (High Streams, Low Views) hits.
- **⚡ Interactive Filters**: Filter dashboard data by specific Artists to benchmark performance.

## 📂 Project Structure

```bash
├── Spotify_Youtube.csv   # Dataset (Platform Metrics)
├── analysis.py           # Standalone script for CLI-based EDA
├── app.py                # Main Streamlit Dashboard application
├── requirements.txt      # Project Dependencies
└── README.md             # Project Documentation
```

## 🛠️ Installation & Usage

### Prerequisites
- Python 3.9 or higher

### 1. Clone the Repository
```bash
git clone https://github.com/your-username/spotify-youtube-analysis.git
cd spotify-youtube-analysis
```

### 2. Install Dependencies
```bash
pip install -r requirements.txt
```

### 3. Run the Dashboard
```bash
streamlit run app.py
```
The application will open in your default browser at `http://localhost:8501`.

### 4. Run Raw Analysis (Optional)
To see statistical summaries in your terminal:
```bash
python analysis.py
```

## 📈 Key Insights
- **Platform Correlation**: While there is a positive correlation between views and streams, YouTube tends to drive higher absolute numbers for viral music videos.
- **Artist Strategies**: Some artists (e.g., electronic/dance) perform significantly better on YouTube, while album-focused artists see higher engagement on Spotify.

## 🤝 Contributing
Contributions are welcome! Please feel free to submit a Pull Request.

## 📜 License
This project is open-source and available under the simple [MIT License](LICENSE).
