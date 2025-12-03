import streamlit as st
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime
import pandas as pd
from project import (
    get_weather_data, 
    suggest_activities, 
    get_local_time_utc,
    WEATHER_CODES,
    activity_suggestions
)

# Page config
st.set_page_config(
    page_title="🌤️ Weather & Activities App",
    page_icon="🌤️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for styling
st.markdown("""
<style>
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(90deg, #74b9ff, #0984e3);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        font-size: 3rem;
        font-weight: bold;
        margin-bottom: 2rem;
    }
    
    .weather-card {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        margin: 1rem 0;
        box-shadow: 0 8px 32px 0 rgba(31, 38, 135, 0.37);
    }
    
    .activity-card {
        background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        margin: 0.5rem 0;
        box-shadow: 0 4px 15px 0 rgba(31, 38, 135, 0.2);
    }
    
    .metric-card {
        background: rgba(255, 255, 255, 0.1);
        backdrop-filter: blur(10px);
        border-radius: 10px;
        padding: 1rem;
        border: 1px solid rgba(255, 255, 255, 0.2);
    }
    
    .stApp {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
</style>
""", unsafe_allow_html=True)

def get_weather_emoji(condition):
    """Return emoji based on weather condition"""
    emojis = {
        "Clear": "☀️",
        "Cloudy": "☁️", 
        "Rain": "🌧️",
        "Snow": "❄️",
        "Fog": "🌫️",
        "Thunderstorm": "⛈️",
        "Unknown": "🌤️"
    }
    return emojis.get(condition, "🌤️")

def create_weather_gauge(temperature):
    """Create a temperature gauge chart"""
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = temperature if temperature != "N/A" else 0,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Temperature (°C)"},
        delta = {'reference': 20},
        gauge = {
            'axis': {'range': [None, 50]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 10], 'color': "lightgray"},
                {'range': [10, 25], 'color': "gray"},
                {'range': [25, 50], 'color': "orange"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 35
            }
        }
    ))
    
    fig.update_layout(
        height=300,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={'color': "white"}
    )
    return fig

def create_wind_speed_chart(wind_speed):
    """Create a wind speed indicator"""
    if wind_speed == "N/A":
        wind_speed = 0
        
    fig = go.Figure(go.Indicator(
        mode = "gauge+number",
        value = wind_speed,
        title = {'text': "Wind Speed (km/h)"},
        gauge = {
            'axis': {'range': [None, 100]},
            'bar': {'color': "green"},
            'steps': [
                {'range': [0, 20], 'color': "lightgreen"},
                {'range': [20, 50], 'color': "yellow"},
                {'range': [50, 100], 'color': "red"}
            ]
        }
    ))
    
    fig.update_layout(
        height=300,
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font={'color': "white"}
    )
    return fig

def main():
    # Header
    st.markdown('<h1 class="main-header">🌤️ Weather & Activities App</h1>', unsafe_allow_html=True)
    st.markdown("### Discover the weather and get personalized activity suggestions!")
    
    # Sidebar for input
    with st.sidebar:
        st.markdown("## 🌍 Location Settings")
        city_input = st.text_input(
            "Enter city name:",
            placeholder="e.g., Paris, Tokyo, New York",
            help="Enter any city name to get current weather data"
        )
        
        search_button = st.button("🔍 Get Weather", use_container_width=True)
        
        st.markdown("---")
        st.markdown("## 📊 App Info")
        st.info("This app uses the Open-Meteo API to fetch real-time weather data and suggests activities based on current conditions.")
        
        # Show available weather conditions
        with st.expander("Weather Conditions"):
            unique_conditions = list(set(WEATHER_CODES.values()))
            for condition in unique_conditions:
                st.write(f"{get_weather_emoji(condition)} {condition}")

    # Main content
    if search_button and city_input:
        with st.spinner(f"🔍 Fetching weather data for {city_input}..."):
            weather_data = get_weather_data(city_input)
        
        if weather_data:
            # Location and time info
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.markdown(f"""
                <div class="weather-card">
                    <h2>📍 {weather_data['city']}, {weather_data['country']}</h2>
                    <h3>🕒 Local Time: {get_local_time_utc(weather_data['longitude'])}</h3>
                </div>
                """, unsafe_allow_html=True)
            
            with col2:
                condition_emoji = get_weather_emoji(weather_data['condition'])
                st.markdown(f"""
                <div style="text-align: center; font-size: 4rem; margin-top: 2rem;">
                    {condition_emoji}
                </div>
                <div style="text-align: center; font-size: 1.5rem; color: white;">
                    {weather_data['condition']}
                </div>
                """, unsafe_allow_html=True)
            
            # Weather metrics
            st.markdown("## 🌡️ Weather Details")
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.metric(
                    label="🌡️ Temperature",
                    value=f"{weather_data['temperature']}°C" if weather_data['temperature'] != "N/A" else "N/A"
                )
            
            with col2:
                st.metric(
                    label="💨 Wind Speed", 
                    value=f"{weather_data['wind_speed']} km/h" if weather_data['wind_speed'] != "N/A" else "N/A"
                )
            
            with col3:
                st.metric(
                    label="🌤️ Condition",
                    value=weather_data['condition']
                )
            
            # Weather charts
            st.markdown("## 📊 Weather Visualization")
            col1, col2 = st.columns(2)
            
            with col1:
                if weather_data['temperature'] != "N/A":
                    temp_chart = create_weather_gauge(weather_data['temperature'])
                    st.plotly_chart(temp_chart, use_container_width=True)
            
            with col2:
                if weather_data['wind_speed'] != "N/A":
                    wind_chart = create_wind_speed_chart(weather_data['wind_speed'])
                    st.plotly_chart(wind_chart, use_container_width=True)
            
            # Activity suggestions
            st.markdown("## 🎯 Suggested Activities")
            activities = suggest_activities(weather_data['condition'])
            
            cols = st.columns(len(activities))
            for idx, (col, activity) in enumerate(zip(cols, activities)):
                with col:
                    st.markdown(f"""
                    <div class="activity-card">
                        <h4>Activity {idx + 1}</h4>
                        <p>{activity}</p>
                    </div>
                    """, unsafe_allow_html=True)
            
            # Weather condition distribution (for fun)
            st.markdown("## 🌈 Weather Conditions Overview")
            condition_data = pd.DataFrame({
                'Condition': list(activity_suggestions.keys()),
                'Activities Count': [len(activities) for activities in activity_suggestions.values()]
            })
            
            fig = px.bar(
                condition_data, 
                x='Condition', 
                y='Activities Count',
                title="Number of Activities per Weather Condition",
                color='Activities Count',
                color_continuous_scale='viridis'
            )
            fig.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font={'color': "white"}
            )
            st.plotly_chart(fig, use_container_width=True)
            
        else:
            st.error("❌ Could not retrieve weather data for the given location. Please check the city name and try again.")
    
    elif not city_input and search_button:
        st.warning("⚠️ Please enter a city name to get weather data.")
    
    else:
        # Welcome screen
        st.markdown("""
        ## Welcome! 👋
        
        Enter a city name in the sidebar to get started. This app will show you:
        
        - 🌡️ Current weather conditions
        - 📊 Interactive weather visualizations  
        - 🎯 Personalized activity suggestions
        - 🕒 Local time information
        
        **Features:**
        - Real-time weather data from Open-Meteo API
        - Beautiful interactive charts and gauges
        - Activity recommendations based on weather
        - Responsive design with modern UI
        """)
        
        # Example cities
        st.markdown("### 🌍 Try these popular cities:")
        example_cities = ["London", "Tokyo", "New York", "Paris", "Sydney", "Mumbai"]
        cols = st.columns(3)
        
        for idx, city in enumerate(example_cities):
            with cols[idx % 3]:
                if st.button(f"📍 {city}", key=f"example_{city}"):
                    st.session_state.example_city = city
                    st.rerun()
        
        # Handle example city selection
        if hasattr(st.session_state, 'example_city'):
            city_input = st.session_state.example_city
            del st.session_state.example_city
            
            with st.spinner(f"🔍 Fetching weather data for {city_input}..."):
                weather_data = get_weather_data(city_input)
            
            if weather_data:
                st.success(f"✅ Weather data loaded for {city_input}!")
                st.rerun()

if __name__ == "__main__":
    main()