<<<<<<< HEAD
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
import plotly.figure_factory as ff
import warnings
warnings.filterwarnings('ignore')

# ======================
# PAGE CONFIG & STYLING
# ======================
st.set_page_config(
    page_title="Global Terrorism Analytics",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS for modern styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .main > div {
        padding-top: 2rem;
        font-family: 'Inter', sans-serif;
    }
    
    /* Metrics styling */
    .stMetric {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
        transition: transform 0.3s ease;
    }
    
    .stMetric:hover {
        transform: translateY(-5px);
    }
    
    /* Custom metric card */
    .metric-card {
        background: linear-gradient(135deg, #f8f9ff 0%, #ffffff 100%);
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        border: 1px solid #e8ecf3;
        border-left: 5px solid #667eea;
        margin-bottom: 1.5rem;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
        transform: translateY(-3px);
    }
    
    /* Section headers */
    .section-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #2c3e50;
        margin-bottom: 1rem;
        padding: 1rem 0;
        border-bottom: 4px solid #667eea;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
    }
    
    /* Insight boxes */
    .insight-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin: 1.5rem 0;
        color: white;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    
    .insight-box h3 {
        margin-bottom: 1rem;
        font-size: 1.3rem;
    }
    
    .insight-box ul {
        list-style: none;
        padding: 0;
    }
    
    .insight-box li {
        padding: 0.5rem 0;
        border-bottom: 1px solid rgba(255,255,255,0.2);
    }
    
    .insight-box li:last-child {
        border-bottom: none;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Sidebar content */
    .sidebar-header {
        background: rgba(255,255,255,0.1);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        backdrop-filter: blur(10px);
    }
    
    /* Fix selectbox styling */
    .stSelectbox > label {
        color: white !important;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    .stSelectbox > div > div {
        background-color: rgba(255,255,255,0.95);
        border-radius: 10px;
        border: 2px solid rgba(255,255,255,0.3);
    }
    
    .stSelectbox > div > div > div {
        color: #2c3e50 !important;
        font-weight: 500;
    }
    
    /* Fix multiselect styling */
    .stMultiSelect > label {
        color: white !important;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    .stMultiSelect > div > div {
        background-color: rgba(255,255,255,0.95);
        border-radius: 10px;
        border: 2px solid rgba(255,255,255,0.3);
    }
    
    /* Fix slider styling */
    .stSlider > label {
        color: white !important;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    /* Error and warning styling */
    .stAlert > div {
        border-radius: 10px;
        border-left: 4px solid #e74c3c;
    }
    
    /* Loading spinner */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
    
    /* Footer styling */
    .footer {
        background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-top: 3rem;
    }
    
    /* Chart containers */
    .js-plotly-plot, .plotly {
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        overflow: hidden;
    }
</style>
""", unsafe_allow_html=True)

# ======================
# ENHANCED DATA LOADING WITH ERROR HANDLING
# ======================
@st.cache_data
def load_and_process_data():
    """Enhanced data loading with comprehensive error handling"""
    try:
        # Try to load the data
        url = "https://github.com/Kushal-Narendracumar7/GTD_Analysis/releases/download/%23GlobalTerrorismDB/preprocessed_globalterrorismDB.csv"
        df = pd.read_csv(url)
        
        if df.empty:
            st.error("⚠️ Dataset is empty. Please check your data file.")
            return pd.DataFrame()
        
        st.success(f"✅ Successfully loaded {len(df):,} records")
        
        # Enhanced preprocessing with error handling
        try:
            # Clean year data
            df['year'] = pd.to_numeric(df['year'], errors='coerce')
            df = df.dropna(subset=['year'])
            df['year'] = df['year'].astype(int)
            
            # Create decade bins with proper handling
            df['decade'] = pd.cut(
                df['year'], 
                bins=[1969, 1979, 1989, 1999, 2009, 2017, 2020], 
                labels=['1970s', '1980s', '1990s', '2000s', '2010s', '2020s'],
                include_lowest=True
            )
            
            # Clean month data with better error handling
            df['month'] = pd.to_numeric(df['month'], errors='coerce')
            df = df[(df['month'] >= 1) & (df['month'] <= 12)]
            df['month_name'] = pd.to_datetime(df['month'], format='%m', errors='coerce').dt.month_name()
            
            # Handle casualties with proper error handling
            casualty_cols = ['total_casualities']
            for col in casualty_cols:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
            
            # Create casualty categories with proper binning
            df['casualties_category'] = pd.cut(
                df['total_casualities'], 
                bins=[-1, 0, 1, 10, 50, float('inf')], 
                labels=['None', 'Low', 'Medium', 'High', 'Extreme']
            )
            
            # Clean string columns
            string_cols = ['region.1', 'country.1', 'attacktype', 'weapon', 'group']
            for col in string_cols:
                if col in df.columns:
                    df[col] = df[col].fillna('Unknown').astype(str)
            
            # Handle coordinates
            coord_cols = ['latitude', 'longitude']
            for col in coord_cols:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors='coerce')
            
            # Remove rows with invalid coordinates for mapping
            df_coords = df.dropna(subset=['latitude', 'longitude'])
            df.loc[df_coords.index, 'has_coords'] = True
            df['has_coords'] = df['has_coords'].fillna(False)
            
            return df
            
        except Exception as preprocessing_error:
            st.error(f"⚠️ Data preprocessing error: {preprocessing_error}")
            return pd.DataFrame()
            
    except FileNotFoundError:
        st.error("⚠️ Data file 'preprocessed_globalterrorismDB.csv' not found. Please upload the dataset.")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"⚠️ Error loading data: {e}")
        return pd.DataFrame()

# ======================
# ENHANCED UTILITY FUNCTIONS
# ======================
def safe_division(numerator, denominator):
    """Safe division to avoid division by zero"""
    return numerator / denominator if denominator != 0 else 0

def format_number(num):
    """Format large numbers with appropriate suffixes"""
    if num >= 1_000_000:
        return f"{num/1_000_000:.1f}M"
    elif num >= 1_000:
        return f"{num/1_000:.1f}K"
    else:
        return str(int(num))

def create_enhanced_chart(fig, title):
    """Apply consistent styling to all charts"""
    fig.update_layout(
        title=dict(
            text=title,
            font=dict(family="Inter", size=18, color="#2c3e50"),
            x=0.5,
            xanchor='center'
        ),
        font=dict(family="Inter", color="#2c3e50"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=60, l=60, r=60, b=60),
    )
    return fig

# Load data
df = load_and_process_data()

if df.empty:
    st.stop()

# ======================
# ENHANCED SIDEBAR NAVIGATION
# ======================
st.sidebar.markdown("""
<div class="sidebar-header">
    <h1 style="color: white; font-size: 2.5rem; margin: 0; text-align: center;">🕵️</h1>
    <h2 style="color: white; margin: 0.5rem 0; text-align: center;">Global Terrorism</h2>
    <p style="color: #e8e8e8; margin: 0; text-align: center; font-style: italic;">Intelligence Dashboard</p>
</div>
""", unsafe_allow_html=True)

analysis_options = {
    "📊 Executive Overview": "overview",
    "📈 Temporal Analysis": "temporal", 
    "🗺️ Geographic Intelligence": "geographic",
    "⚔️ Attack Methodology": "methodology",
    "👥 Group Dynamics": "groups",
    "🎯 Target Analysis": "targets",
    "📋 Advanced Analytics": "advanced",
    "📊 Data Explorer": "explorer"
}

selected_section = st.sidebar.selectbox(
    "🎛️ Select Analysis Module",
    list(analysis_options.keys()),
    index=0
)

current_section = analysis_options[selected_section]

# Enhanced filters in sidebar
st.sidebar.markdown("### 🎛️ Intelligence Filters")

# Year range filter with validation
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.sidebar.slider(
    "📅 Year Range", 
    min_year, max_year, 
    (min_year, max_year),
    help="Select the time period for analysis"
)

# Region filter with select all option
available_regions = sorted(df['region.1'].unique())
all_regions = st.sidebar.checkbox("Select All Regions", value=True)
if all_regions:
    selected_regions = available_regions
else:
    selected_regions = st.sidebar.multiselect(
        "🌍 Regions",
        available_regions,
        default=available_regions[:3]
    )

# Additional filters
casualty_threshold = st.sidebar.slider(
    "💀 Minimum Casualties",
    0, int(df['total_casualities'].max()), 0,
    help="Filter incidents by minimum casualty count"
)

# Filter data based on sidebar selections
try:
    filtered_df = df[
        (df['year'] >= year_range[0]) & 
        (df['year'] <= year_range[1]) &
        (df['region.1'].isin(selected_regions)) &
        (df['total_casualities'] >= casualty_threshold)
    ].copy()
    
    if filtered_df.empty:
        st.warning("⚠️ No data matches the current filters. Please adjust your selection.")
        st.stop()
        
except Exception as filter_error:
    st.error(f"Error applying filters: {filter_error}")
    filtered_df = df.copy()

# Display current filter info
st.sidebar.markdown(f"""
**Current Selection:**
- **Records**: {len(filtered_df):,}
- **Years**: {year_range[0]} - {year_range[1]}
- **Regions**: {len(selected_regions)}
""")

# ======================
# ENHANCED EXECUTIVE OVERVIEW
# ======================
if current_section == "overview":
    st.markdown('<h1 class="section-header">🎯 Executive Intelligence Overview</h1>', unsafe_allow_html=True)
    
    # Enhanced Key Metrics Row with better formatting
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_attacks = len(filtered_df)
        prev_attacks = len(df[(df['year'] >= year_range[0]-1) & (df['year'] < year_range[0])])
        delta_attacks = total_attacks - prev_attacks if prev_attacks > 0 else None
        st.metric("Total Incidents", f"{total_attacks:,}", delta=delta_attacks)
    
    with col2:
        total_casualties = int(filtered_df['total_casualities'].sum())
        avg_casualties = safe_division(total_casualties, total_attacks)
        st.metric("Total Casualties", f"{total_casualties:,}", delta=f"Avg: {avg_casualties:.1f}")
    
    with col3:
        active_groups = filtered_df['group'].nunique()
        known_groups = filtered_df[filtered_df['group'] != 'Unknown']['group'].nunique()
        st.metric("Active Groups", f"{active_groups:,}", delta=f"Known: {known_groups}")
    
    with col4:
        affected_countries = filtered_df['country.1'].nunique()
        affected_regions = filtered_df['region.1'].nunique()
        st.metric("Affected Countries", f"{affected_countries:,}", delta=f"Regions: {affected_regions}")
    
    # Enhanced Insights Box with dynamic content
    deadliest_year = filtered_df.groupby('year')['total_casualities'].sum().idxmax()
    peak_incidents_year = filtered_df.groupby('year').size().idxmax()
    most_affected_region = filtered_df['region.1'].value_counts().index[0]
    most_common_attack = filtered_df['attacktype'].value_counts().index[0]
    
    st.markdown(f"""
    <div class="insight-box">
        <h3>🎯 Key Intelligence Insights</h3>
        <ul>
            <li><b>Deadliest Year:</b> {deadliest_year} with {filtered_df[filtered_df['year'] == deadliest_year]['total_casualities'].sum():,} casualties</li>
            <li><b>Peak Activity:</b> {peak_incidents_year} recorded the highest number of incidents ({filtered_df[filtered_df['year'] == peak_incidents_year].shape[0]:,})</li>
            <li><b>Primary Hotspot:</b> {most_affected_region} accounts for {filtered_df[filtered_df['region.1'] == most_affected_region].shape[0]:,} incidents</li>
            <li><b>Dominant Method:</b> {most_common_attack} represents the most common attack type</li>
            <li><b>Lethality Trend:</b> Average casualties per incident: {avg_casualties:.2f}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced Overview Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Enhanced decade-wise trend
        decade_data = filtered_df.groupby('decade').agg({
            'decade': 'count',
            'total_casualities': 'sum'
        }).rename(columns={'decade': 'incidents'}).reset_index()
        
        fig = px.bar(
            decade_data, x='decade', y='incidents',
            title="📊 Incidents by Decade",
            color='total_casualities',
            color_continuous_scale="Viridis",
            text='incidents',
            hover_data={'total_casualities': ':,'}
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "📊 Incidents by Decade")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Enhanced regional distribution
        region_data = filtered_df['region.1'].value_counts().head(8)
        fig = px.pie(
            values=region_data.values, 
            names=region_data.index,
            title="🌍 Regional Distribution (Top 8)",
            color_discrete_sequence=px.colors.qualitative.Set3,
            hover_data=[region_data.values]
        )
        fig.update_traces(
            textposition='inside', 
            textinfo='percent+label',
            hovertemplate='<b>%{label}</b><br>Incidents: %{value:,}<br>Percentage: %{percent}<extra></extra>'
        )
        fig = create_enhanced_chart(fig, "🌍 Regional Distribution (Top 8)")
        st.plotly_chart(fig, use_container_width=True)
    
    # Additional overview metrics
    col1, col2 = st.columns(2)
    
    with col1:
        # Casualty severity distribution
        severity_data = filtered_df['casualties_category'].value_counts()
        fig = px.bar(
            x=severity_data.index, y=severity_data.values,
            title="⚠️ Incident Severity Distribution",
            color=severity_data.values,
            color_continuous_scale="Reds",
            text=severity_data.values
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "⚠️ Incident Severity Distribution")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Top 10 most active groups
        top_groups = filtered_df[filtered_df['group'] != 'Unknown']['group'].value_counts().head(10)
        fig = px.bar(
            x=top_groups.values, y=top_groups.index,
            title="👥 Most Active Organizations",
            orientation='h',
            color=top_groups.values,
            color_continuous_scale="Plasma",
            text=top_groups.values
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "👥 Most Active Organizations")
        st.plotly_chart(fig, use_container_width=True)

# ======================
# ENHANCED TEMPORAL ANALYSIS
# ======================
elif current_section == "temporal":
    st.markdown('<h1 class="section-header">📈 Temporal Intelligence Analysis</h1>', unsafe_allow_html=True)
    
    # Enhanced year-over-year analysis
    yearly_data = filtered_df.groupby('year').agg({
        'year': 'count',
        'total_casualities': 'sum',
        'group': 'nunique'
    }).rename(columns={'year': 'incidents', 'group': 'active_groups'}).reset_index()
    
    # Create subplot with multiple metrics
    fig = make_subplots(
        rows=3, cols=1,
        subplot_titles=('📈 Incidents Over Time', '💀 Casualties Over Time', '👥 Active Groups Over Time'),
        vertical_spacing=0.08,
        specs=[[{"secondary_y": True}], [{"secondary_y": True}], [{"secondary_y": False}]]
    )
    
    # Incidents trend
    fig.add_trace(
        go.Scatter(
            x=yearly_data['year'], 
            y=yearly_data['incidents'],
            mode='lines+markers',
            name='Incidents',
            line=dict(color='#667eea', width=3),
            marker=dict(size=8),
            fill='tonexty'
        ), row=1, col=1
    )
    
    # Casualties trend
    fig.add_trace(
        go.Scatter(
            x=yearly_data['year'], 
            y=yearly_data['total_casualities'],
            mode='lines+markers',
            name='Casualties',
            line=dict(color='#f093fb', width=3),
            marker=dict(size=8),
            fill='tonexty'
        ), row=2, col=1
    )
    
    # Active groups trend
    fig.add_trace(
        go.Scatter(
            x=yearly_data['year'], 
            y=yearly_data['active_groups'],
            mode='lines+markers',
            name='Active Groups',
            line=dict(color='#ffa726', width=3),
            marker=dict(size=8),
            fill='tonexty'
        ), row=3, col=1
    )
    
    fig.update_layout(
        height=800,
        font=dict(family="Inter", color="#2c3e50"),
        plot_bgcolor='rgba(0,0,0,0)',
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Enhanced seasonal and monthly analysis
    col1, col2 = st.columns(2)
    
    with col1:
        # Monthly patterns with improved ordering
        monthly_data = filtered_df.groupby('month').agg({
            'month': 'count',
            'total_casualities': 'mean'
        }).rename(columns={'month': 'incidents'}).reset_index()
        
        month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        monthly_data['month_name'] = [month_names[i-1] for i in monthly_data['month']]
        
        fig = px.bar(
            monthly_data, x='month_name', y='incidents',
            title="📅 Monthly Activity Patterns",
            color='total_casualities',
            color_continuous_scale="Plasma",
            text='incidents',
            hover_data={'total_casualities': ':.1f'}
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "📅 Monthly Activity Patterns")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Enhanced casualty severity trends over decades
        severity_decade = filtered_df.groupby(['decade', 'casualties_category']).size().reset_index(name='count')
        fig = px.bar(
            severity_decade, x='decade', y='count', 
            color='casualties_category',
            title="⚠️ Casualty Severity Evolution",
            color_discrete_sequence=px.colors.sequential.Reds_r,
            text='count'
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='inside')
        fig = create_enhanced_chart(fig, "⚠️ Casualty Severity Evolution")
        st.plotly_chart(fig, use_container_width=True)
    
    # Time series forecasting insights (simplified)
    st.markdown("### 📊 Trend Analysis")
    
    # Calculate growth rates and trends
    recent_years = yearly_data.tail(5)
    if len(recent_years) >= 2:
        incident_trend = (recent_years['incidents'].iloc[-1] - recent_years['incidents'].iloc[0]) / len(recent_years)
        casualty_trend = (recent_years['total_casualities'].iloc[-1] - recent_years['total_casualities'].iloc[0]) / len(recent_years)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Incident Trend (5-year avg)", f"{incident_trend:+.1f}/year")
        with col2:
            st.metric("Casualty Trend (5-year avg)", f"{casualty_trend:+.1f}/year")
        with col3:
            peak_year = yearly_data.loc[yearly_data['incidents'].idxmax(), 'year']
            st.metric("Peak Activity Year", f"{int(peak_year)}")

# ======================
# ENHANCED GEOGRAPHIC INTELLIGENCE
# ======================
elif current_section == "geographic":
    st.markdown('<h1 class="section-header">🗺️ Geographic Intelligence</h1>', unsafe_allow_html=True)
    
    # Enhanced world map with better data handling
    geo_df = filtered_df[filtered_df['has_coords'] == True].copy()
    
    if not geo_df.empty:
        country_stats = geo_df.groupby('country.1').agg({
            'country.1': 'count',
            'total_casualities': ['sum', 'mean'],
            'latitude': 'mean',
            'longitude': 'mean'
        })
        
        # Flatten column names
        country_stats.columns = ['incidents', 'total_casualties', 'avg_casualties', 'latitude', 'longitude']
        country_stats = country_stats.reset_index()
        
        # Create enhanced scatter mapbox
        fig = px.scatter_mapbox(
            country_stats,
            lat='latitude', lon='longitude',
            size='incidents', 
            color='total_casualties',
            hover_name='country.1',
            hover_data={
                'incidents': ':,',
                'total_casualties': ':,',
                'avg_casualties': ':.1f',
                'latitude': False,
                'longitude': False
            },
            title="🗺️ Global Terrorism Hotspots",
            size_max=25,
            color_continuous_scale="Reds",
            zoom=1
        )
        
        fig.update_layout(
            mapbox_style="carto-positron",
            mapbox_zoom=1.2,
            height=600,
            font=dict(family="Inter"),
            margin=dict(t=60, l=0, r=0, b=0)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("⚠️ No geographic coordinates available for the selected data.")
    
    # Enhanced regional risk assessment
    col1, col2 = st.columns(2)
    
    with col1:
        region_stats = filtered_df.groupby('region.1').agg({
            'region.1': 'count',
            'total_casualities': ['sum', 'mean', 'std']
        })
        region_stats.columns = ['incidents', 'total_casualties', 'avg_casualties', 'std_casualties']
        region_stats = region_stats.reset_index()
        region_stats['std_casualties'] = region_stats['std_casualties'].fillna(0)
        
        fig = px.scatter(
            region_stats, 
            x='incidents', 
            y='avg_casualties',
            size='total_casualties', 
            color='std_casualties',
            hover_name='region.1',
            title="📊 Regional Risk Assessment Matrix",
            color_continuous_scale="Viridis",
            size_max=30,
            hover_data={
                'incidents': ':,',
                'avg_casualties': ':.1f',
                'total_casualties': ':,',
                'std_casualties': ':.1f'
            }
        )
        
        # Add quadrant lines for risk assessment
        max_incidents = region_stats['incidents'].max()
        max_casualties = region_stats['avg_casualties'].max()
        
        fig.add_hline(y=max_casualties/2, line_dash="dash", line_color="red", opacity=0.5)
        fig.add_vline(x=max_incidents/2, line_dash="dash", line_color="red", opacity=0.5)
        
        fig = create_enhanced_chart(fig, "📊 Regional Risk Assessment Matrix")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Enhanced country ranking
        top_countries = filtered_df.groupby('country.1').agg({
            'country.1': 'count',
            'total_casualities': 'sum'
        }).rename(columns={'country.1': 'incidents'}).reset_index()
        top_countries = top_countries.nlargest(15, 'incidents')
        
        fig = px.bar(
            top_countries, 
            x='incidents', 
            y='country.1',
            title="🏴 Most Affected Countries (Top 15)",
            orientation='h',
            color='total_casualities',
            color_continuous_scale="Oranges",
            text='incidents',
            hover_data={'total_casualities': ':,'}
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "🏴 Most Affected Countries (Top 15)")
        st.plotly_chart(fig, use_container_width=True)
    
    # Geographic clustering analysis
    st.markdown("### 🎯 Geographic Intelligence Summary")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        most_affected_country = filtered_df['country.1'].value_counts().index[0]
        country_incidents = filtered_df['country.1'].value_counts().iloc[0]
        st.metric("Hotspot Country", most_affected_country, f"{country_incidents:,} incidents")
    
    with col2:
        most_dangerous_region = region_stats.loc[region_stats['avg_casualties'].idxmax(), 'region.1']
        max_avg_casualties = region_stats['avg_casualties'].max()
        st.metric("Deadliest Region", most_dangerous_region, f"{max_avg_casualties:.1f} avg casualties")
    
    with col3:
        countries_with_coords = len(geo_df['country.1'].unique()) if not geo_df.empty else 0
        total_countries = filtered_df['country.1'].nunique()
        st.metric("Mapped Countries", f"{countries_with_coords}/{total_countries}")
    
    with col4:
        cross_border_groups = filtered_df.groupby('group')['country.1'].nunique().sort_values(ascending=False)
        if len(cross_border_groups) > 0:
            top_international = cross_border_groups.iloc[0]
            st.metric("Max Countries (Single Group)", f"{top_international}")

# ======================
# ENHANCED ATTACK METHODOLOGY
# ======================
elif current_section == "methodology":
    st.markdown('<h1 class="section-header">⚔️ Attack Methodology Analysis</h1>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Enhanced attack type analysis with casualties
        attack_stats = filtered_df.groupby('attacktype').agg({
            'attacktype': 'count',
            'total_casualities': ['sum', 'mean']
        })
        attack_stats.columns = ['incidents', 'total_casualties', 'avg_casualties']
        attack_stats = attack_stats.reset_index()
        
        fig = px.pie(
            attack_stats, 
            values='incidents', 
            names='attacktype',
            title="💣 Attack Type Distribution",
            color_discrete_sequence=px.colors.qualitative.Set2,
            hover_data={'total_casualties': ':,', 'avg_casualties': ':.1f'}
        )
        fig.update_traces(
            textposition='inside', 
            textinfo='percent+label',
            hovertemplate='<b>%{label}</b><br>Incidents: %{value:,}<br>Percentage: %{percent}<br>Total Casualties: %{customdata[0]:,}<br>Avg Casualties: %{customdata[1]:.1f}<extra></extra>',
            customdata=attack_stats[['total_casualties', 'avg_casualties']].values
        )
        fig = create_enhanced_chart(fig, "💣 Attack Type Distribution")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Enhanced weapon analysis
        weapon_stats = filtered_df.groupby('weapon').agg({
            'weapon': 'count',
            'total_casualities': 'sum'
        }).rename(columns={'weapon': 'incidents'}).reset_index()
        weapon_stats = weapon_stats.nlargest(10, 'incidents')
        
        fig = px.bar(
            weapon_stats, 
            x='weapon', 
            y='incidents',
            title="🔫 Weapon Preferences (Top 10)",
            color='total_casualities',
            color_continuous_scale="Reds",
            text='incidents',
            hover_data={'total_casualities': ':,'}
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig.update_layout(xaxis_tickangle=-45)
        fig = create_enhanced_chart(fig, "🔫 Weapon Preferences (Top 10)")
        st.plotly_chart(fig, use_container_width=True)
    
    # Enhanced methodology evolution analysis
    evolution_data = filtered_df.groupby(['decade', 'attacktype']).size().reset_index(name='count')
    fig = px.bar(
        evolution_data, 
        x='decade', 
        y='count', 
        color='attacktype',
        title="📈 Evolution of Attack Methodologies",
        color_discrete_sequence=px.colors.qualitative.Pastel,
        text='count'
    )
    fig.update_traces(texttemplate='%{text:,}', textposition='inside')
    fig = create_enhanced_chart(fig, "📈 Evolution of Attack Methodologies")
    st.plotly_chart(fig, use_container_width=True)
    
    # Lethality analysis
    col1, col2 = st.columns(2)
    
    with col1:
        # Most lethal attack types
        lethality_data = attack_stats.nlargest(8, 'avg_casualties')
        fig = px.bar(
            lethality_data,
            x='avg_casualties',
            y='attacktype',
            title="💀 Most Lethal Attack Types",
            orientation='h',
            color='avg_casualties',
            color_continuous_scale="Reds",
            text='avg_casualties',
            hover_data={'incidents': ':,', 'total_casualties': ':,'}
        )
        fig.update_traces(texttemplate='%{text:.1f}', textposition='outside')
        fig = create_enhanced_chart(fig, "💀 Most Lethal Attack Types")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Attack-weapon combination analysis
        combo_data = filtered_df.groupby(['attacktype', 'weapon']).size().reset_index(name='count')
        combo_data = combo_data.nlargest(15, 'count')
        combo_data['combination'] = combo_data['attacktype'] + ' + ' + combo_data['weapon']
        
        fig = px.bar(
            combo_data,
            x='count',
            y='combination',
            title="🎯 Top Attack-Weapon Combinations",
            orientation='h',
            color='count',
            color_continuous_scale="Viridis",
            text='count'
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "🎯 Top Attack-Weapon Combinations")
        st.plotly_chart(fig, use_container_width=True)

# ======================
# ENHANCED GROUP DYNAMICS
# ======================
elif current_section == "groups":
    st.markdown('<h1 class="section-header">👥 Group Dynamics & Networks</h1>', unsafe_allow_html=True)
    
    # Filter out unknown groups for better analysis
    known_groups_df = filtered_df[filtered_df['group'] != 'Unknown'].copy()
    
    if not known_groups_df.empty:
        # Enhanced group analysis
        group_stats = known_groups_df.groupby('group').agg({
            'group': 'count',
            'total_casualities': ['sum', 'mean'],
            'country.1': 'nunique',
            'year': ['min', 'max']
        })
        
        group_stats.columns = ['incidents', 'total_casualties', 'avg_casualties', 'countries', 'first_year', 'last_year']
        group_stats = group_stats.reset_index()
        group_stats['active_years'] = group_stats['last_year'] - group_stats['first_year'] + 1
        group_stats = group_stats.nlargest(20, 'incidents')
        
        # Enhanced treemap with multiple metrics
        fig = px.treemap(
            group_stats.head(15), 
            path=['group'], 
            values='incidents',
            color='total_casualties',
            title="👥 Most Active Organizations",
            color_continuous_scale="Viridis",
            hover_data={
                'incidents': ':,',
                'total_casualties': ':,',
                'avg_casualties': ':.1f',
                'countries': True,
                'active_years': True
            }
        )
        fig.update_traces(
            hovertemplate='<b>%{label}</b><br>Incidents: %{value:,}<br>Total Casualties: %{color:,}<br>Avg Casualties: %{customdata[0]:.1f}<br>Countries: %{customdata[1]}<br>Active Years: %{customdata[2]}<extra></extra>',
            customdata=group_stats.head(15)[['avg_casualties', 'countries', 'active_years']].values
        )
        fig.update_layout(height=500, font=dict(family="Inter"))
        st.plotly_chart(fig, use_container_width=True)
        
        # Enhanced group analysis charts
        col1, col2 = st.columns(2)
        
        with col1:
            # Most lethal organizations
            deadliest_groups = group_stats.nlargest(12, 'total_casualties')
            fig = px.bar(
                deadliest_groups, 
                x='total_casualties', 
                y='group',
                title="💀 Deadliest Organizations",
                orientation='h',
                color='avg_casualties',
                color_continuous_scale="Reds",
                text='total_casualties',
                hover_data={'incidents': ':,', 'avg_casualties': ':.1f', 'countries': True}
            )
            fig.update_traces(texttemplate='%{text:,}', textposition='outside')
            fig = create_enhanced_chart(fig, "💀 Deadliest Organizations")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Most international groups
            international_groups = group_stats.nlargest(12, 'countries')
            fig = px.bar(
                international_groups,
                x='countries',
                y='group',
                title="🌍 Most International Organizations",
                orientation='h',
                color='incidents',
                color_continuous_scale="Blues",
                text='countries',
                hover_data={'incidents': ':,', 'total_casualties': ':,', 'active_years': True}
            )
            fig.update_traces(texttemplate='%{text}', textposition='outside')
            fig = create_enhanced_chart(fig, "🌍 Most International Organizations")
            st.plotly_chart(fig, use_container_width=True)
        
        # Group activity timeline
        timeline_data = known_groups_df.groupby(['year', 'group']).size().reset_index(name='incidents')
        top_5_groups = group_stats.head(5)['group'].tolist()
        timeline_filtered = timeline_data[timeline_data['group'].isin(top_5_groups)]
        
        fig = px.line(
            timeline_filtered,
            x='year',
            y='incidents',
            color='group',
            title="📈 Top 5 Groups Activity Timeline",
            markers=True,
            hover_data={'incidents': ':,'}
        )
        fig = create_enhanced_chart(fig, "📈 Top 5 Groups Activity Timeline")
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        st.warning("⚠️ No known groups found in the selected data.")

# ======================
# NEW TARGET ANALYSIS SECTION
# ======================
elif current_section == "targets":
    st.markdown('<h1 class="section-header">🎯 Target Analysis</h1>', unsafe_allow_html=True)
    
    # Check if target columns exist
    target_columns = [col for col in filtered_df.columns if 'target' in col.lower()]
    
    if target_columns:
        # Use the first target column found
        target_col = target_columns[0]
        
        # Target type analysis
        target_stats = filtered_df.groupby(target_col).agg({
            target_col: 'count',
            'total_casualities': ['sum', 'mean']
        })
        target_stats.columns = ['incidents', 'total_casualties', 'avg_casualties']
        target_stats = target_stats.reset_index()
        target_stats = target_stats[target_stats[target_col] != 'Unknown'].nlargest(15, 'incidents')
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.pie(
                target_stats.head(10),
                values='incidents',
                names=target_col,
                title="🎯 Primary Target Types",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            fig = create_enhanced_chart(fig, "🎯 Primary Target Types")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(
                target_stats.head(10),
                x='avg_casualties',
                y=target_col,
                title="💀 Most Lethal Target Types",
                orientation='h',
                color='avg_casualties',
                color_continuous_scale="Reds",
                text='avg_casualties'
            )
            fig.update_traces(texttemplate='%{text:.1f}', textposition='outside')
            fig = create_enhanced_chart(fig, "💀 Most Lethal Target Types")
            st.plotly_chart(fig, use_container_width=True)
        
        # Target evolution over time
        target_evolution = filtered_df.groupby(['decade', target_col]).size().reset_index(name='count')
        top_targets = target_stats.head(8)[target_col].tolist()
        target_evolution = target_evolution[target_evolution[target_col].isin(top_targets)]
        
        fig = px.bar(
            target_evolution,
            x='decade',
            y='count',
            color=target_col,
            title="📈 Target Evolution Over Decades",
            text='count'
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='inside')
        fig = create_enhanced_chart(fig, "📈 Target Evolution Over Decades")
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        st.info("ℹ️ Target information not available in the current dataset.")
        
        # Alternative analysis using available data
        st.markdown("### 🏢 Alternative Analysis: Attack Locations")
        
        # Analyze by attack success, region, etc.
        if 'success' in filtered_df.columns:
            success_data = filtered_df['success'].value_counts()
            fig = px.pie(
                values=success_data.values,
                names=['Failed', 'Successful'] if success_data.index[0] == 0 else ['Successful', 'Failed'],
                title="✅ Attack Success Rate"
            )
            fig = create_enhanced_chart(fig, "✅ Attack Success Rate")
            st.plotly_chart(fig, use_container_width=True)

# ======================
# ENHANCED ADVANCED ANALYTICS
# ======================
elif current_section == "advanced":
    st.markdown('<h1 class="section-header">📊 Advanced Analytics</h1>', unsafe_allow_html=True)
    
    # Enhanced correlation analysis
    numeric_cols = ['year', 'month', 'total_casualities']
    if 'latitude' in filtered_df.columns and 'longitude' in filtered_df.columns:
        numeric_cols.extend(['latitude', 'longitude'])
    
    # Only include columns that exist and have numeric data
    available_numeric_cols = [col for col in numeric_cols if col in filtered_df.columns]
    
    if len(available_numeric_cols) > 1:
        corr_data = filtered_df[available_numeric_cols].corr()
        
        fig = px.imshow(
            corr_data,
            title="📊 Correlation Matrix",
            color_continuous_scale="RdBu",
            aspect="auto",
            text_auto=True
        )
        fig.update_layout(
            font=dict(family="Inter"),
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Statistical insights
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Statistical Summary")
        if len(available_numeric_cols) > 0:
            summary_stats = filtered_df[available_numeric_cols].describe()
            st.dataframe(summary_stats, use_container_width=True)
        
        # Distribution analysis
        st.markdown("### 📊 Casualty Distribution")
        fig = px.histogram(
            filtered_df[filtered_df['total_casualities'] > 0],
            x='total_casualities',
            nbins=30,
            title="Distribution of Casualties per Incident",
            marginal="box"
        )
        fig.update_layout(
            xaxis_title="Casualties",
            yaxis_title="Frequency"
        )
        fig = create_enhanced_chart(fig, "Distribution of Casualties per Incident")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Advanced insights
        st.markdown("### 🎯 Key Insights")
        
        total_incidents = len(filtered_df)
        total_casualties = filtered_df['total_casualities'].sum()
        avg_casualties = total_casualties / total_incidents if total_incidents > 0 else 0
        
        # Calculate percentiles
        casualty_percentiles = filtered_df['total_casualities'].quantile([0.5, 0.75, 0.9, 0.95])
        
        insights = f"""
        **Incident Statistics:**
        - Total Incidents: {total_incidents:,}
        - Total Casualties: {total_casualties:,}
        - Average Casualties: {avg_casualties:.2f}
        
        **Casualty Percentiles:**
        - 50th percentile: {casualty_percentiles[0.5]:.0f}
        - 75th percentile: {casualty_percentiles[0.75]:.0f}
        - 90th percentile: {casualty_percentiles[0.9]:.0f}
        - 95th percentile: {casualty_percentiles[0.95]:.0f}
        
        **Data Quality:**
        - Records with coordinates: {filtered_df['has_coords'].sum():,}
        - Known groups: {len(filtered_df[filtered_df['group'] != 'Unknown']):,}
        - Data completeness: {(1 - filtered_df.isnull().sum().sum() / (len(filtered_df) * len(filtered_df.columns))):.1%}
        """
        
        st.markdown(insights)
        
        # Risk assessment matrix
        st.markdown("### ⚠️ Risk Assessment")
        
        # Create risk categories based on frequency and severity
        region_risk = filtered_df.groupby('region.1').agg({
            'region.1': 'count',
            'total_casualities': 'mean'
        }).rename(columns={'region.1': 'frequency'}).reset_index()
        
        # Normalize for risk scoring
        region_risk['frequency_score'] = (region_risk['frequency'] - region_risk['frequency'].min()) / (region_risk['frequency'].max() - region_risk['frequency'].min())
        region_risk['severity_score'] = (region_risk['total_casualities'] - region_risk['total_casualities'].min()) / (region_risk['total_casualities'].max() - region_risk['total_casualities'].min())
        region_risk['risk_score'] = (region_risk['frequency_score'] + region_risk['severity_score']) / 2
        
        # Display top risk regions
        top_risk = region_risk.nlargest(5, 'risk_score')[['region.1', 'risk_score']]
        fig = px.bar(
            top_risk,
            x='risk_score',
            y='region.1',
            title="🚨 Highest Risk Regions",
            orientation='h',
            color='risk_score',
            color_continuous_scale="Reds",
            text='risk_score'
        )
        fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
        fig = create_enhanced_chart(fig, "🚨 Highest Risk Regions")
        st.plotly_chart(fig, use_container_width=True)

# ======================
# NEW DATA EXPLORER SECTION
# ======================
elif current_section == "explorer":
    st.markdown('<h1 class="section-header">📊 Interactive Data Explorer</h1>', unsafe_allow_html=True)
    
    # Enhanced filtering options
    st.markdown("### 🔍 Advanced Filters")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        attack_types = ['All'] + sorted(filtered_df['attacktype'].unique().tolist())
        attack_type_filter = st.selectbox("🎯 Attack Type", attack_types)
        
        weapons = ['All'] + sorted(filtered_df['weapon'].unique().tolist())
        weapon_filter = st.selectbox("🔫 Weapon Type", weapons)
    
    with col2:
        groups = ['All'] + sorted([g for g in filtered_df['group'].unique() if g != 'Unknown'])
        group_filter = st.selectbox("👥 Organization", groups)
        
        countries = ['All'] + sorted(filtered_df['country.1'].unique().tolist())
        country_filter = st.selectbox("🌍 Country", countries)
    
    with col3:
        casualty_range = st.slider(
            "💀 Casualty Range",
            0, int(filtered_df['total_casualities'].max()),
            (0, int(filtered_df['total_casualities'].max()))
        )
        
        # Success filter if available
        if 'success' in filtered_df.columns:
            success_filter = st.selectbox("✅ Success Status", ['All', 'Successful', 'Failed'])
        else:
            success_filter = 'All'
    
    # Apply explorer filters
    explorer_df = filtered_df.copy()
    
    if attack_type_filter != 'All':
        explorer_df = explorer_df[explorer_df['attacktype'] == attack_type_filter]
    if weapon_filter != 'All':
        explorer_df = explorer_df[explorer_df['weapon'] == weapon_filter]
    if group_filter != 'All':
        explorer_df = explorer_df[explorer_df['group'] == group_filter]
    if country_filter != 'All':
        explorer_df = explorer_df[explorer_df['country.1'] == country_filter]
    
    explorer_df = explorer_df[
        (explorer_df['total_casualities'] >= casualty_range[0]) &
        (explorer_df['total_casualities'] <= casualty_range[1])
    ]
    
    if success_filter != 'All' and 'success' in explorer_df.columns:
        success_value = 1 if success_filter == 'Successful' else 0
        explorer_df = explorer_df[explorer_df['success'] == success_value]
    
    # Display filtered results summary
    st.markdown(f"### 📊 Filtered Results: {len(explorer_df):,} incidents")
    
    if not explorer_df.empty:
        # Quick stats for filtered data
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Incidents", f"{len(explorer_df):,}")
        with col2:
            st.metric("Total Casualties", f"{explorer_df['total_casualities'].sum():,}")
        with col3:
            st.metric("Avg Casualties", f"{explorer_df['total_casualities'].mean():.1f}")
        with col4:
            st.metric("Countries Affected", f"{explorer_df['country.1'].nunique()}")
        
        # Interactive data table with search and sort
        st.markdown("### 🔍 Detailed Records")
        
        # Select columns to display
        display_cols = st.multiselect(
            "Select columns to display:",
            options=['year', 'month', 'country.1', 'region.1', 'attacktype', 'weapon', 'group', 'total_casualities'],
            default=['year', 'country.1', 'region.1', 'attacktype', 'weapon', 'group', 'total_casualities']
        )
        
        if display_cols:
            # Sort options
            sort_col = st.selectbox("Sort by:", display_cols, index=len(display_cols)-1)
            sort_order = st.radio("Sort order:", ['Descending', 'Ascending'], horizontal=True)
            
            # Apply sorting
            ascending = True if sort_order == 'Ascending' else False
            display_df = explorer_df[display_cols].sort_values(sort_col, ascending=ascending)
            
            # Display with pagination
            page_size = st.selectbox("Records per page:", [25, 50, 100, 200], index=1)
            
            # Calculate pagination
            total_rows = len(display_df)
            total_pages = (total_rows + page_size - 1) // page_size
            
            if total_pages > 1:
                page_num = st.selectbox(f"Page (1-{total_pages}):", range(1, total_pages + 1))
                start_idx = (page_num - 1) * page_size
                end_idx = start_idx + page_size
                display_df = display_df.iloc[start_idx:end_idx]
            
            st.dataframe(display_df, use_container_width=True, height=600)
            
            # Export option
            if st.button("📥 Export Filtered Data"):
                csv = explorer_df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"terrorism_data_filtered_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv"
                )
        
    else:
        st.warning("⚠️ No data matches the current filter criteria. Please adjust your filters.")

# ======================
# ENHANCED FOOTER
# ======================
st.markdown("---")
st.markdown(f"""
<div class="footer">
    <h3>🕵️ Global Terrorism Intelligence Dashboard</h3>
    <p><strong>Data-Driven Security Analytics & Intelligence</strong></p>
    <div style="margin: 1rem 0;">
        <span>📊 Records Analyzed: {len(filtered_df):,}</span> | 
        <span>⏱️ Analysis Period: {year_range[0]}-{year_range[1]}</span> | 
        <span>🌍 Regions: {len(selected_regions)}</span>
    </div>
    <p style="font-size: 0.9em; opacity: 0.8;">
        Built with Streamlit & Plotly | Enhanced for Portfolio Excellence<br>
        Last Updated: {datetime.now().strftime('%B %d, %Y at %H:%M UTC')}
    </p>
</div>
""", unsafe_allow_html=True)
=======
import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
import plotly.figure_factory as ff
import warnings
warnings.filterwarnings('ignore')

# ======================
# PAGE CONFIG & STYLING
# ======================
st.set_page_config(
    page_title="Global Terrorism Analytics",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Enhanced Custom CSS for modern styling
st.markdown("""
<style>
    /* Import Google Fonts */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
    
    /* Global Styles */
    .main > div {
        padding-top: 2rem;
        font-family: 'Inter', sans-serif;
    }
    
    /* Metrics styling */
    .stMetric {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 15px;
        color: white;
        box-shadow: 0 8px 25px rgba(102, 126, 234, 0.3);
        transition: transform 0.3s ease;
    }
    
    .stMetric:hover {
        transform: translateY(-5px);
    }
    
    /* Custom metric card */
    .metric-card {
        background: linear-gradient(135deg, #f8f9ff 0%, #ffffff 100%);
        padding: 2rem;
        border-radius: 15px;
        box-shadow: 0 10px 30px rgba(0, 0, 0, 0.1);
        border: 1px solid #e8ecf3;
        border-left: 5px solid #667eea;
        margin-bottom: 1.5rem;
        transition: all 0.3s ease;
    }
    
    .metric-card:hover {
        box-shadow: 0 15px 40px rgba(0, 0, 0, 0.15);
        transform: translateY(-3px);
    }
    
    /* Section headers */
    .section-header {
        font-size: 2.5rem;
        font-weight: 700;
        color: #2c3e50;
        margin-bottom: 1rem;
        padding: 1rem 0;
        border-bottom: 4px solid #667eea;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
    }
    
    /* Insight boxes */
    .insight-box {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 2rem;
        border-radius: 15px;
        margin: 1.5rem 0;
        color: white;
        box-shadow: 0 10px 30px rgba(102, 126, 234, 0.3);
    }
    
    .insight-box h3 {
        margin-bottom: 1rem;
        font-size: 1.3rem;
    }
    
    .insight-box ul {
        list-style: none;
        padding: 0;
    }
    
    .insight-box li {
        padding: 0.5rem 0;
        border-bottom: 1px solid rgba(255,255,255,0.2);
    }
    
    .insight-box li:last-child {
        border-bottom: none;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background: linear-gradient(180deg, #667eea 0%, #764ba2 100%);
    }
    
    /* Sidebar content */
    .sidebar-header {
        background: rgba(255,255,255,0.1);
        padding: 2rem;
        border-radius: 15px;
        margin-bottom: 2rem;
        backdrop-filter: blur(10px);
    }
    
    /* Fix selectbox styling */
    .stSelectbox > label {
        color: white !important;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    .stSelectbox > div > div {
        background-color: rgba(255,255,255,0.95);
        border-radius: 10px;
        border: 2px solid rgba(255,255,255,0.3);
    }
    
    .stSelectbox > div > div > div {
        color: #2c3e50 !important;
        font-weight: 500;
    }
    
    /* Fix multiselect styling */
    .stMultiSelect > label {
        color: white !important;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    .stMultiSelect > div > div {
        background-color: rgba(255,255,255,0.95);
        border-radius: 10px;
        border: 2px solid rgba(255,255,255,0.3);
    }
    
    /* Fix slider styling */
    .stSlider > label {
        color: white !important;
        font-weight: 600;
        font-size: 1.1rem;
    }
    
    /* Error and warning styling */
    .stAlert > div {
        border-radius: 10px;
        border-left: 4px solid #e74c3c;
    }
    
    /* Loading spinner */
    .stSpinner > div {
        border-top-color: #667eea !important;
    }
    
    /* Footer styling */
    .footer {
        background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
        padding: 2rem;
        border-radius: 15px;
        color: white;
        text-align: center;
        margin-top: 3rem;
    }
    
    /* Chart containers */
    .js-plotly-plot, .plotly {
        border-radius: 15px;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
        overflow: hidden;
    }
</style>
""", unsafe_allow_html=True)

# ======================
# ENHANCED DATA LOADING WITH ERROR HANDLING
# ======================
@st.cache_data
def load_and_process_data():
    """Enhanced data loading with comprehensive error handling"""
    try:
        # Try to load the data
        df = pd.read_csv("preprocessed_globalterrorismDB.csv")
        
        if df.empty:
            st.error("⚠️ Dataset is empty. Please check your data file.")
            return pd.DataFrame()
        
        st.success(f"✅ Successfully loaded {len(df):,} records")
        
        # Enhanced preprocessing with error handling
        try:
            # Clean year data
            df['year'] = pd.to_numeric(df['year'], errors='coerce')
            df = df.dropna(subset=['year'])
            df['year'] = df['year'].astype(int)
            
            # Create decade bins with proper handling
            df['decade'] = pd.cut(
                df['year'], 
                bins=[1969, 1979, 1989, 1999, 2009, 2017, 2020], 
                labels=['1970s', '1980s', '1990s', '2000s', '2010s', '2020s'],
                include_lowest=True
            )
            
            # Clean month data with better error handling
            df['month'] = pd.to_numeric(df['month'], errors='coerce')
            df = df[(df['month'] >= 1) & (df['month'] <= 12)]
            df['month_name'] = pd.to_datetime(df['month'], format='%m', errors='coerce').dt.month_name()
            
            # Handle casualties with proper error handling
            casualty_cols = ['total_casualities']
            for col in casualty_cols:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors='coerce').fillna(0)
            
            # Create casualty categories with proper binning
            df['casualties_category'] = pd.cut(
                df['total_casualities'], 
                bins=[-1, 0, 1, 10, 50, float('inf')], 
                labels=['None', 'Low', 'Medium', 'High', 'Extreme']
            )
            
            # Clean string columns
            string_cols = ['region.1', 'country.1', 'attacktype', 'weapon', 'group']
            for col in string_cols:
                if col in df.columns:
                    df[col] = df[col].fillna('Unknown').astype(str)
            
            # Handle coordinates
            coord_cols = ['latitude', 'longitude']
            for col in coord_cols:
                if col in df.columns:
                    df[col] = pd.to_numeric(df[col], errors='coerce')
            
            # Remove rows with invalid coordinates for mapping
            df_coords = df.dropna(subset=['latitude', 'longitude'])
            df.loc[df_coords.index, 'has_coords'] = True
            df['has_coords'] = df['has_coords'].fillna(False)
            
            return df
            
        except Exception as preprocessing_error:
            st.error(f"⚠️ Data preprocessing error: {preprocessing_error}")
            return pd.DataFrame()
            
    except FileNotFoundError:
        st.error("⚠️ Data file 'preprocessed_globalterrorismDB.csv' not found. Please upload the dataset.")
        return pd.DataFrame()
    except Exception as e:
        st.error(f"⚠️ Error loading data: {e}")
        return pd.DataFrame()

# ======================
# ENHANCED UTILITY FUNCTIONS
# ======================
def safe_division(numerator, denominator):
    """Safe division to avoid division by zero"""
    return numerator / denominator if denominator != 0 else 0

def format_number(num):
    """Format large numbers with appropriate suffixes"""
    if num >= 1_000_000:
        return f"{num/1_000_000:.1f}M"
    elif num >= 1_000:
        return f"{num/1_000:.1f}K"
    else:
        return str(int(num))

def create_enhanced_chart(fig, title):
    """Apply consistent styling to all charts"""
    fig.update_layout(
        title=dict(
            text=title,
            font=dict(family="Inter", size=18, color="#2c3e50"),
            x=0.5,
            xanchor='center'
        ),
        font=dict(family="Inter", color="#2c3e50"),
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(t=60, l=60, r=60, b=60),
    )
    return fig

# Load data
df = load_and_process_data()

if df.empty:
    st.stop()

# ======================
# ENHANCED SIDEBAR NAVIGATION
# ======================
st.sidebar.markdown("""
<div class="sidebar-header">
    <h1 style="color: white; font-size: 2.5rem; margin: 0; text-align: center;">🕵️</h1>
    <h2 style="color: white; margin: 0.5rem 0; text-align: center;">Global Terrorism</h2>
    <p style="color: #e8e8e8; margin: 0; text-align: center; font-style: italic;">Intelligence Dashboard</p>
</div>
""", unsafe_allow_html=True)

analysis_options = {
    "📊 Executive Overview": "overview",
    "📈 Temporal Analysis": "temporal", 
    "🗺️ Geographic Intelligence": "geographic",
    "⚔️ Attack Methodology": "methodology",
    "👥 Group Dynamics": "groups",
    "🎯 Target Analysis": "targets",
    "📋 Advanced Analytics": "advanced",
    "📊 Data Explorer": "explorer"
}

selected_section = st.sidebar.selectbox(
    "🎛️ Select Analysis Module",
    list(analysis_options.keys()),
    index=0
)

current_section = analysis_options[selected_section]

# Enhanced filters in sidebar
st.sidebar.markdown("### 🎛️ Intelligence Filters")

# Year range filter with validation
min_year, max_year = int(df['year'].min()), int(df['year'].max())
year_range = st.sidebar.slider(
    "📅 Year Range", 
    min_year, max_year, 
    (min_year, max_year),
    help="Select the time period for analysis"
)

# Region filter with select all option
available_regions = sorted(df['region.1'].unique())
all_regions = st.sidebar.checkbox("Select All Regions", value=True)
if all_regions:
    selected_regions = available_regions
else:
    selected_regions = st.sidebar.multiselect(
        "🌍 Regions",
        available_regions,
        default=available_regions[:3]
    )

# Additional filters
casualty_threshold = st.sidebar.slider(
    "💀 Minimum Casualties",
    0, int(df['total_casualities'].max()), 0,
    help="Filter incidents by minimum casualty count"
)

# Filter data based on sidebar selections
try:
    filtered_df = df[
        (df['year'] >= year_range[0]) & 
        (df['year'] <= year_range[1]) &
        (df['region.1'].isin(selected_regions)) &
        (df['total_casualities'] >= casualty_threshold)
    ].copy()
    
    if filtered_df.empty:
        st.warning("⚠️ No data matches the current filters. Please adjust your selection.")
        st.stop()
        
except Exception as filter_error:
    st.error(f"Error applying filters: {filter_error}")
    filtered_df = df.copy()

# Display current filter info
st.sidebar.markdown(f"""
**Current Selection:**
- **Records**: {len(filtered_df):,}
- **Years**: {year_range[0]} - {year_range[1]}
- **Regions**: {len(selected_regions)}
""")

# ======================
# ENHANCED EXECUTIVE OVERVIEW
# ======================
if current_section == "overview":
    st.markdown('<h1 class="section-header">🎯 Executive Intelligence Overview</h1>', unsafe_allow_html=True)
    
    # Enhanced Key Metrics Row with better formatting
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_attacks = len(filtered_df)
        prev_attacks = len(df[(df['year'] >= year_range[0]-1) & (df['year'] < year_range[0])])
        delta_attacks = total_attacks - prev_attacks if prev_attacks > 0 else None
        st.metric("Total Incidents", f"{total_attacks:,}", delta=delta_attacks)
    
    with col2:
        total_casualties = int(filtered_df['total_casualities'].sum())
        avg_casualties = safe_division(total_casualties, total_attacks)
        st.metric("Total Casualties", f"{total_casualties:,}", delta=f"Avg: {avg_casualties:.1f}")
    
    with col3:
        active_groups = filtered_df['group'].nunique()
        known_groups = filtered_df[filtered_df['group'] != 'Unknown']['group'].nunique()
        st.metric("Active Groups", f"{active_groups:,}", delta=f"Known: {known_groups}")
    
    with col4:
        affected_countries = filtered_df['country.1'].nunique()
        affected_regions = filtered_df['region.1'].nunique()
        st.metric("Affected Countries", f"{affected_countries:,}", delta=f"Regions: {affected_regions}")
    
    # Enhanced Insights Box with dynamic content
    deadliest_year = filtered_df.groupby('year')['total_casualities'].sum().idxmax()
    peak_incidents_year = filtered_df.groupby('year').size().idxmax()
    most_affected_region = filtered_df['region.1'].value_counts().index[0]
    most_common_attack = filtered_df['attacktype'].value_counts().index[0]
    
    st.markdown(f"""
    <div class="insight-box">
        <h3>🎯 Key Intelligence Insights</h3>
        <ul>
            <li><b>Deadliest Year:</b> {deadliest_year} with {filtered_df[filtered_df['year'] == deadliest_year]['total_casualities'].sum():,} casualties</li>
            <li><b>Peak Activity:</b> {peak_incidents_year} recorded the highest number of incidents ({filtered_df[filtered_df['year'] == peak_incidents_year].shape[0]:,})</li>
            <li><b>Primary Hotspot:</b> {most_affected_region} accounts for {filtered_df[filtered_df['region.1'] == most_affected_region].shape[0]:,} incidents</li>
            <li><b>Dominant Method:</b> {most_common_attack} represents the most common attack type</li>
            <li><b>Lethality Trend:</b> Average casualties per incident: {avg_casualties:.2f}</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Enhanced Overview Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Enhanced decade-wise trend
        decade_data = filtered_df.groupby('decade').agg({
            'decade': 'count',
            'total_casualities': 'sum'
        }).rename(columns={'decade': 'incidents'}).reset_index()
        
        fig = px.bar(
            decade_data, x='decade', y='incidents',
            title="📊 Incidents by Decade",
            color='total_casualities',
            color_continuous_scale="Viridis",
            text='incidents',
            hover_data={'total_casualities': ':,'}
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "📊 Incidents by Decade")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Enhanced regional distribution
        region_data = filtered_df['region.1'].value_counts().head(8)
        fig = px.pie(
            values=region_data.values, 
            names=region_data.index,
            title="🌍 Regional Distribution (Top 8)",
            color_discrete_sequence=px.colors.qualitative.Set3,
            hover_data=[region_data.values]
        )
        fig.update_traces(
            textposition='inside', 
            textinfo='percent+label',
            hovertemplate='<b>%{label}</b><br>Incidents: %{value:,}<br>Percentage: %{percent}<extra></extra>'
        )
        fig = create_enhanced_chart(fig, "🌍 Regional Distribution (Top 8)")
        st.plotly_chart(fig, use_container_width=True)
    
    # Additional overview metrics
    col1, col2 = st.columns(2)
    
    with col1:
        # Casualty severity distribution
        severity_data = filtered_df['casualties_category'].value_counts()
        fig = px.bar(
            x=severity_data.index, y=severity_data.values,
            title="⚠️ Incident Severity Distribution",
            color=severity_data.values,
            color_continuous_scale="Reds",
            text=severity_data.values
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "⚠️ Incident Severity Distribution")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Top 10 most active groups
        top_groups = filtered_df[filtered_df['group'] != 'Unknown']['group'].value_counts().head(10)
        fig = px.bar(
            x=top_groups.values, y=top_groups.index,
            title="👥 Most Active Organizations",
            orientation='h',
            color=top_groups.values,
            color_continuous_scale="Plasma",
            text=top_groups.values
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "👥 Most Active Organizations")
        st.plotly_chart(fig, use_container_width=True)

# ======================
# ENHANCED TEMPORAL ANALYSIS
# ======================
elif current_section == "temporal":
    st.markdown('<h1 class="section-header">📈 Temporal Intelligence Analysis</h1>', unsafe_allow_html=True)
    
    # Enhanced year-over-year analysis
    yearly_data = filtered_df.groupby('year').agg({
        'year': 'count',
        'total_casualities': 'sum',
        'group': 'nunique'
    }).rename(columns={'year': 'incidents', 'group': 'active_groups'}).reset_index()
    
    # Create subplot with multiple metrics
    fig = make_subplots(
        rows=3, cols=1,
        subplot_titles=('📈 Incidents Over Time', '💀 Casualties Over Time', '👥 Active Groups Over Time'),
        vertical_spacing=0.08,
        specs=[[{"secondary_y": True}], [{"secondary_y": True}], [{"secondary_y": False}]]
    )
    
    # Incidents trend
    fig.add_trace(
        go.Scatter(
            x=yearly_data['year'], 
            y=yearly_data['incidents'],
            mode='lines+markers',
            name='Incidents',
            line=dict(color='#667eea', width=3),
            marker=dict(size=8),
            fill='tonexty'
        ), row=1, col=1
    )
    
    # Casualties trend
    fig.add_trace(
        go.Scatter(
            x=yearly_data['year'], 
            y=yearly_data['total_casualities'],
            mode='lines+markers',
            name='Casualties',
            line=dict(color='#f093fb', width=3),
            marker=dict(size=8),
            fill='tonexty'
        ), row=2, col=1
    )
    
    # Active groups trend
    fig.add_trace(
        go.Scatter(
            x=yearly_data['year'], 
            y=yearly_data['active_groups'],
            mode='lines+markers',
            name='Active Groups',
            line=dict(color='#ffa726', width=3),
            marker=dict(size=8),
            fill='tonexty'
        ), row=3, col=1
    )
    
    fig.update_layout(
        height=800,
        font=dict(family="Inter", color="#2c3e50"),
        plot_bgcolor='rgba(0,0,0,0)',
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Enhanced seasonal and monthly analysis
    col1, col2 = st.columns(2)
    
    with col1:
        # Monthly patterns with improved ordering
        monthly_data = filtered_df.groupby('month').agg({
            'month': 'count',
            'total_casualities': 'mean'
        }).rename(columns={'month': 'incidents'}).reset_index()
        
        month_names = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun',
                      'Jul', 'Aug', 'Sep', 'Oct', 'Nov', 'Dec']
        monthly_data['month_name'] = [month_names[i-1] for i in monthly_data['month']]
        
        fig = px.bar(
            monthly_data, x='month_name', y='incidents',
            title="📅 Monthly Activity Patterns",
            color='total_casualities',
            color_continuous_scale="Plasma",
            text='incidents',
            hover_data={'total_casualities': ':.1f'}
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "📅 Monthly Activity Patterns")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Enhanced casualty severity trends over decades
        severity_decade = filtered_df.groupby(['decade', 'casualties_category']).size().reset_index(name='count')
        fig = px.bar(
            severity_decade, x='decade', y='count', 
            color='casualties_category',
            title="⚠️ Casualty Severity Evolution",
            color_discrete_sequence=px.colors.sequential.Reds_r,
            text='count'
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='inside')
        fig = create_enhanced_chart(fig, "⚠️ Casualty Severity Evolution")
        st.plotly_chart(fig, use_container_width=True)
    
    # Time series forecasting insights (simplified)
    st.markdown("### 📊 Trend Analysis")
    
    # Calculate growth rates and trends
    recent_years = yearly_data.tail(5)
    if len(recent_years) >= 2:
        incident_trend = (recent_years['incidents'].iloc[-1] - recent_years['incidents'].iloc[0]) / len(recent_years)
        casualty_trend = (recent_years['total_casualities'].iloc[-1] - recent_years['total_casualities'].iloc[0]) / len(recent_years)
        
        col1, col2, col3 = st.columns(3)
        with col1:
            st.metric("Incident Trend (5-year avg)", f"{incident_trend:+.1f}/year")
        with col2:
            st.metric("Casualty Trend (5-year avg)", f"{casualty_trend:+.1f}/year")
        with col3:
            peak_year = yearly_data.loc[yearly_data['incidents'].idxmax(), 'year']
            st.metric("Peak Activity Year", f"{int(peak_year)}")

# ======================
# ENHANCED GEOGRAPHIC INTELLIGENCE
# ======================
elif current_section == "geographic":
    st.markdown('<h1 class="section-header">🗺️ Geographic Intelligence</h1>', unsafe_allow_html=True)
    
    # Enhanced world map with better data handling
    geo_df = filtered_df[filtered_df['has_coords'] == True].copy()
    
    if not geo_df.empty:
        country_stats = geo_df.groupby('country.1').agg({
            'country.1': 'count',
            'total_casualities': ['sum', 'mean'],
            'latitude': 'mean',
            'longitude': 'mean'
        })
        
        # Flatten column names
        country_stats.columns = ['incidents', 'total_casualties', 'avg_casualties', 'latitude', 'longitude']
        country_stats = country_stats.reset_index()
        
        # Create enhanced scatter mapbox
        fig = px.scatter_mapbox(
            country_stats,
            lat='latitude', lon='longitude',
            size='incidents', 
            color='total_casualties',
            hover_name='country.1',
            hover_data={
                'incidents': ':,',
                'total_casualties': ':,',
                'avg_casualties': ':.1f',
                'latitude': False,
                'longitude': False
            },
            title="🗺️ Global Terrorism Hotspots",
            size_max=25,
            color_continuous_scale="Reds",
            zoom=1
        )
        
        fig.update_layout(
            mapbox_style="carto-positron",
            mapbox_zoom=1.2,
            height=600,
            font=dict(family="Inter"),
            margin=dict(t=60, l=0, r=0, b=0)
        )
        
        st.plotly_chart(fig, use_container_width=True)
    else:
        st.warning("⚠️ No geographic coordinates available for the selected data.")
    
    # Enhanced regional risk assessment
    col1, col2 = st.columns(2)
    
    with col1:
        region_stats = filtered_df.groupby('region.1').agg({
            'region.1': 'count',
            'total_casualities': ['sum', 'mean', 'std']
        })
        region_stats.columns = ['incidents', 'total_casualties', 'avg_casualties', 'std_casualties']
        region_stats = region_stats.reset_index()
        region_stats['std_casualties'] = region_stats['std_casualties'].fillna(0)
        
        fig = px.scatter(
            region_stats, 
            x='incidents', 
            y='avg_casualties',
            size='total_casualties', 
            color='std_casualties',
            hover_name='region.1',
            title="📊 Regional Risk Assessment Matrix",
            color_continuous_scale="Viridis",
            size_max=30,
            hover_data={
                'incidents': ':,',
                'avg_casualties': ':.1f',
                'total_casualties': ':,',
                'std_casualties': ':.1f'
            }
        )
        
        # Add quadrant lines for risk assessment
        max_incidents = region_stats['incidents'].max()
        max_casualties = region_stats['avg_casualties'].max()
        
        fig.add_hline(y=max_casualties/2, line_dash="dash", line_color="red", opacity=0.5)
        fig.add_vline(x=max_incidents/2, line_dash="dash", line_color="red", opacity=0.5)
        
        fig = create_enhanced_chart(fig, "📊 Regional Risk Assessment Matrix")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Enhanced country ranking
        top_countries = filtered_df.groupby('country.1').agg({
            'country.1': 'count',
            'total_casualities': 'sum'
        }).rename(columns={'country.1': 'incidents'}).reset_index()
        top_countries = top_countries.nlargest(15, 'incidents')
        
        fig = px.bar(
            top_countries, 
            x='incidents', 
            y='country.1',
            title="🏴 Most Affected Countries (Top 15)",
            orientation='h',
            color='total_casualities',
            color_continuous_scale="Oranges",
            text='incidents',
            hover_data={'total_casualities': ':,'}
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "🏴 Most Affected Countries (Top 15)")
        st.plotly_chart(fig, use_container_width=True)
    
    # Geographic clustering analysis
    st.markdown("### 🎯 Geographic Intelligence Summary")
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        most_affected_country = filtered_df['country.1'].value_counts().index[0]
        country_incidents = filtered_df['country.1'].value_counts().iloc[0]
        st.metric("Hotspot Country", most_affected_country, f"{country_incidents:,} incidents")
    
    with col2:
        most_dangerous_region = region_stats.loc[region_stats['avg_casualties'].idxmax(), 'region.1']
        max_avg_casualties = region_stats['avg_casualties'].max()
        st.metric("Deadliest Region", most_dangerous_region, f"{max_avg_casualties:.1f} avg casualties")
    
    with col3:
        countries_with_coords = len(geo_df['country.1'].unique()) if not geo_df.empty else 0
        total_countries = filtered_df['country.1'].nunique()
        st.metric("Mapped Countries", f"{countries_with_coords}/{total_countries}")
    
    with col4:
        cross_border_groups = filtered_df.groupby('group')['country.1'].nunique().sort_values(ascending=False)
        if len(cross_border_groups) > 0:
            top_international = cross_border_groups.iloc[0]
            st.metric("Max Countries (Single Group)", f"{top_international}")

# ======================
# ENHANCED ATTACK METHODOLOGY
# ======================
elif current_section == "methodology":
    st.markdown('<h1 class="section-header">⚔️ Attack Methodology Analysis</h1>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Enhanced attack type analysis with casualties
        attack_stats = filtered_df.groupby('attacktype').agg({
            'attacktype': 'count',
            'total_casualities': ['sum', 'mean']
        })
        attack_stats.columns = ['incidents', 'total_casualties', 'avg_casualties']
        attack_stats = attack_stats.reset_index()
        
        fig = px.pie(
            attack_stats, 
            values='incidents', 
            names='attacktype',
            title="💣 Attack Type Distribution",
            color_discrete_sequence=px.colors.qualitative.Set2,
            hover_data={'total_casualties': ':,', 'avg_casualties': ':.1f'}
        )
        fig.update_traces(
            textposition='inside', 
            textinfo='percent+label',
            hovertemplate='<b>%{label}</b><br>Incidents: %{value:,}<br>Percentage: %{percent}<br>Total Casualties: %{customdata[0]:,}<br>Avg Casualties: %{customdata[1]:.1f}<extra></extra>',
            customdata=attack_stats[['total_casualties', 'avg_casualties']].values
        )
        fig = create_enhanced_chart(fig, "💣 Attack Type Distribution")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Enhanced weapon analysis
        weapon_stats = filtered_df.groupby('weapon').agg({
            'weapon': 'count',
            'total_casualities': 'sum'
        }).rename(columns={'weapon': 'incidents'}).reset_index()
        weapon_stats = weapon_stats.nlargest(10, 'incidents')
        
        fig = px.bar(
            weapon_stats, 
            x='weapon', 
            y='incidents',
            title="🔫 Weapon Preferences (Top 10)",
            color='total_casualities',
            color_continuous_scale="Reds",
            text='incidents',
            hover_data={'total_casualities': ':,'}
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig.update_layout(xaxis_tickangle=-45)
        fig = create_enhanced_chart(fig, "🔫 Weapon Preferences (Top 10)")
        st.plotly_chart(fig, use_container_width=True)
    
    # Enhanced methodology evolution analysis
    evolution_data = filtered_df.groupby(['decade', 'attacktype']).size().reset_index(name='count')
    fig = px.bar(
        evolution_data, 
        x='decade', 
        y='count', 
        color='attacktype',
        title="📈 Evolution of Attack Methodologies",
        color_discrete_sequence=px.colors.qualitative.Pastel,
        text='count'
    )
    fig.update_traces(texttemplate='%{text:,}', textposition='inside')
    fig = create_enhanced_chart(fig, "📈 Evolution of Attack Methodologies")
    st.plotly_chart(fig, use_container_width=True)
    
    # Lethality analysis
    col1, col2 = st.columns(2)
    
    with col1:
        # Most lethal attack types
        lethality_data = attack_stats.nlargest(8, 'avg_casualties')
        fig = px.bar(
            lethality_data,
            x='avg_casualties',
            y='attacktype',
            title="💀 Most Lethal Attack Types",
            orientation='h',
            color='avg_casualties',
            color_continuous_scale="Reds",
            text='avg_casualties',
            hover_data={'incidents': ':,', 'total_casualties': ':,'}
        )
        fig.update_traces(texttemplate='%{text:.1f}', textposition='outside')
        fig = create_enhanced_chart(fig, "💀 Most Lethal Attack Types")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Attack-weapon combination analysis
        combo_data = filtered_df.groupby(['attacktype', 'weapon']).size().reset_index(name='count')
        combo_data = combo_data.nlargest(15, 'count')
        combo_data['combination'] = combo_data['attacktype'] + ' + ' + combo_data['weapon']
        
        fig = px.bar(
            combo_data,
            x='count',
            y='combination',
            title="🎯 Top Attack-Weapon Combinations",
            orientation='h',
            color='count',
            color_continuous_scale="Viridis",
            text='count'
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='outside')
        fig = create_enhanced_chart(fig, "🎯 Top Attack-Weapon Combinations")
        st.plotly_chart(fig, use_container_width=True)

# ======================
# ENHANCED GROUP DYNAMICS
# ======================
elif current_section == "groups":
    st.markdown('<h1 class="section-header">👥 Group Dynamics & Networks</h1>', unsafe_allow_html=True)
    
    # Filter out unknown groups for better analysis
    known_groups_df = filtered_df[filtered_df['group'] != 'Unknown'].copy()
    
    if not known_groups_df.empty:
        # Enhanced group analysis
        group_stats = known_groups_df.groupby('group').agg({
            'group': 'count',
            'total_casualities': ['sum', 'mean'],
            'country.1': 'nunique',
            'year': ['min', 'max']
        })
        
        group_stats.columns = ['incidents', 'total_casualties', 'avg_casualties', 'countries', 'first_year', 'last_year']
        group_stats = group_stats.reset_index()
        group_stats['active_years'] = group_stats['last_year'] - group_stats['first_year'] + 1
        group_stats = group_stats.nlargest(20, 'incidents')
        
        # Enhanced treemap with multiple metrics
        fig = px.treemap(
            group_stats.head(15), 
            path=['group'], 
            values='incidents',
            color='total_casualties',
            title="👥 Most Active Organizations",
            color_continuous_scale="Viridis",
            hover_data={
                'incidents': ':,',
                'total_casualties': ':,',
                'avg_casualties': ':.1f',
                'countries': True,
                'active_years': True
            }
        )
        fig.update_traces(
            hovertemplate='<b>%{label}</b><br>Incidents: %{value:,}<br>Total Casualties: %{color:,}<br>Avg Casualties: %{customdata[0]:.1f}<br>Countries: %{customdata[1]}<br>Active Years: %{customdata[2]}<extra></extra>',
            customdata=group_stats.head(15)[['avg_casualties', 'countries', 'active_years']].values
        )
        fig.update_layout(height=500, font=dict(family="Inter"))
        st.plotly_chart(fig, use_container_width=True)
        
        # Enhanced group analysis charts
        col1, col2 = st.columns(2)
        
        with col1:
            # Most lethal organizations
            deadliest_groups = group_stats.nlargest(12, 'total_casualties')
            fig = px.bar(
                deadliest_groups, 
                x='total_casualties', 
                y='group',
                title="💀 Deadliest Organizations",
                orientation='h',
                color='avg_casualties',
                color_continuous_scale="Reds",
                text='total_casualties',
                hover_data={'incidents': ':,', 'avg_casualties': ':.1f', 'countries': True}
            )
            fig.update_traces(texttemplate='%{text:,}', textposition='outside')
            fig = create_enhanced_chart(fig, "💀 Deadliest Organizations")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            # Most international groups
            international_groups = group_stats.nlargest(12, 'countries')
            fig = px.bar(
                international_groups,
                x='countries',
                y='group',
                title="🌍 Most International Organizations",
                orientation='h',
                color='incidents',
                color_continuous_scale="Blues",
                text='countries',
                hover_data={'incidents': ':,', 'total_casualties': ':,', 'active_years': True}
            )
            fig.update_traces(texttemplate='%{text}', textposition='outside')
            fig = create_enhanced_chart(fig, "🌍 Most International Organizations")
            st.plotly_chart(fig, use_container_width=True)
        
        # Group activity timeline
        timeline_data = known_groups_df.groupby(['year', 'group']).size().reset_index(name='incidents')
        top_5_groups = group_stats.head(5)['group'].tolist()
        timeline_filtered = timeline_data[timeline_data['group'].isin(top_5_groups)]
        
        fig = px.line(
            timeline_filtered,
            x='year',
            y='incidents',
            color='group',
            title="📈 Top 5 Groups Activity Timeline",
            markers=True,
            hover_data={'incidents': ':,'}
        )
        fig = create_enhanced_chart(fig, "📈 Top 5 Groups Activity Timeline")
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        st.warning("⚠️ No known groups found in the selected data.")

# ======================
# NEW TARGET ANALYSIS SECTION
# ======================
elif current_section == "targets":
    st.markdown('<h1 class="section-header">🎯 Target Analysis</h1>', unsafe_allow_html=True)
    
    # Check if target columns exist
    target_columns = [col for col in filtered_df.columns if 'target' in col.lower()]
    
    if target_columns:
        # Use the first target column found
        target_col = target_columns[0]
        
        # Target type analysis
        target_stats = filtered_df.groupby(target_col).agg({
            target_col: 'count',
            'total_casualities': ['sum', 'mean']
        })
        target_stats.columns = ['incidents', 'total_casualties', 'avg_casualties']
        target_stats = target_stats.reset_index()
        target_stats = target_stats[target_stats[target_col] != 'Unknown'].nlargest(15, 'incidents')
        
        col1, col2 = st.columns(2)
        
        with col1:
            fig = px.pie(
                target_stats.head(10),
                values='incidents',
                names=target_col,
                title="🎯 Primary Target Types",
                color_discrete_sequence=px.colors.qualitative.Set3
            )
            fig = create_enhanced_chart(fig, "🎯 Primary Target Types")
            st.plotly_chart(fig, use_container_width=True)
        
        with col2:
            fig = px.bar(
                target_stats.head(10),
                x='avg_casualties',
                y=target_col,
                title="💀 Most Lethal Target Types",
                orientation='h',
                color='avg_casualties',
                color_continuous_scale="Reds",
                text='avg_casualties'
            )
            fig.update_traces(texttemplate='%{text:.1f}', textposition='outside')
            fig = create_enhanced_chart(fig, "💀 Most Lethal Target Types")
            st.plotly_chart(fig, use_container_width=True)
        
        # Target evolution over time
        target_evolution = filtered_df.groupby(['decade', target_col]).size().reset_index(name='count')
        top_targets = target_stats.head(8)[target_col].tolist()
        target_evolution = target_evolution[target_evolution[target_col].isin(top_targets)]
        
        fig = px.bar(
            target_evolution,
            x='decade',
            y='count',
            color=target_col,
            title="📈 Target Evolution Over Decades",
            text='count'
        )
        fig.update_traces(texttemplate='%{text:,}', textposition='inside')
        fig = create_enhanced_chart(fig, "📈 Target Evolution Over Decades")
        st.plotly_chart(fig, use_container_width=True)
        
    else:
        st.info("ℹ️ Target information not available in the current dataset.")
        
        # Alternative analysis using available data
        st.markdown("### 🏢 Alternative Analysis: Attack Locations")
        
        # Analyze by attack success, region, etc.
        if 'success' in filtered_df.columns:
            success_data = filtered_df['success'].value_counts()
            fig = px.pie(
                values=success_data.values,
                names=['Failed', 'Successful'] if success_data.index[0] == 0 else ['Successful', 'Failed'],
                title="✅ Attack Success Rate"
            )
            fig = create_enhanced_chart(fig, "✅ Attack Success Rate")
            st.plotly_chart(fig, use_container_width=True)

# ======================
# ENHANCED ADVANCED ANALYTICS
# ======================
elif current_section == "advanced":
    st.markdown('<h1 class="section-header">📊 Advanced Analytics</h1>', unsafe_allow_html=True)
    
    # Enhanced correlation analysis
    numeric_cols = ['year', 'month', 'total_casualities']
    if 'latitude' in filtered_df.columns and 'longitude' in filtered_df.columns:
        numeric_cols.extend(['latitude', 'longitude'])
    
    # Only include columns that exist and have numeric data
    available_numeric_cols = [col for col in numeric_cols if col in filtered_df.columns]
    
    if len(available_numeric_cols) > 1:
        corr_data = filtered_df[available_numeric_cols].corr()
        
        fig = px.imshow(
            corr_data,
            title="📊 Correlation Matrix",
            color_continuous_scale="RdBu",
            aspect="auto",
            text_auto=True
        )
        fig.update_layout(
            font=dict(family="Inter"),
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Statistical insights
    col1, col2 = st.columns(2)
    
    with col1:
        st.markdown("### 📈 Statistical Summary")
        if len(available_numeric_cols) > 0:
            summary_stats = filtered_df[available_numeric_cols].describe()
            st.dataframe(summary_stats, use_container_width=True)
        
        # Distribution analysis
        st.markdown("### 📊 Casualty Distribution")
        fig = px.histogram(
            filtered_df[filtered_df['total_casualities'] > 0],
            x='total_casualities',
            nbins=30,
            title="Distribution of Casualties per Incident",
            marginal="box"
        )
        fig.update_layout(
            xaxis_title="Casualties",
            yaxis_title="Frequency"
        )
        fig = create_enhanced_chart(fig, "Distribution of Casualties per Incident")
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Advanced insights
        st.markdown("### 🎯 Key Insights")
        
        total_incidents = len(filtered_df)
        total_casualties = filtered_df['total_casualities'].sum()
        avg_casualties = total_casualties / total_incidents if total_incidents > 0 else 0
        
        # Calculate percentiles
        casualty_percentiles = filtered_df['total_casualities'].quantile([0.5, 0.75, 0.9, 0.95])
        
        insights = f"""
        **Incident Statistics:**
        - Total Incidents: {total_incidents:,}
        - Total Casualties: {total_casualties:,}
        - Average Casualties: {avg_casualties:.2f}
        
        **Casualty Percentiles:**
        - 50th percentile: {casualty_percentiles[0.5]:.0f}
        - 75th percentile: {casualty_percentiles[0.75]:.0f}
        - 90th percentile: {casualty_percentiles[0.9]:.0f}
        - 95th percentile: {casualty_percentiles[0.95]:.0f}
        
        **Data Quality:**
        - Records with coordinates: {filtered_df['has_coords'].sum():,}
        - Known groups: {len(filtered_df[filtered_df['group'] != 'Unknown']):,}
        - Data completeness: {(1 - filtered_df.isnull().sum().sum() / (len(filtered_df) * len(filtered_df.columns))):.1%}
        """
        
        st.markdown(insights)
        
        # Risk assessment matrix
        st.markdown("### ⚠️ Risk Assessment")
        
        # Create risk categories based on frequency and severity
        region_risk = filtered_df.groupby('region.1').agg({
            'region.1': 'count',
            'total_casualities': 'mean'
        }).rename(columns={'region.1': 'frequency'}).reset_index()
        
        # Normalize for risk scoring
        region_risk['frequency_score'] = (region_risk['frequency'] - region_risk['frequency'].min()) / (region_risk['frequency'].max() - region_risk['frequency'].min())
        region_risk['severity_score'] = (region_risk['total_casualities'] - region_risk['total_casualities'].min()) / (region_risk['total_casualities'].max() - region_risk['total_casualities'].min())
        region_risk['risk_score'] = (region_risk['frequency_score'] + region_risk['severity_score']) / 2
        
        # Display top risk regions
        top_risk = region_risk.nlargest(5, 'risk_score')[['region.1', 'risk_score']]
        fig = px.bar(
            top_risk,
            x='risk_score',
            y='region.1',
            title="🚨 Highest Risk Regions",
            orientation='h',
            color='risk_score',
            color_continuous_scale="Reds",
            text='risk_score'
        )
        fig.update_traces(texttemplate='%{text:.2f}', textposition='outside')
        fig = create_enhanced_chart(fig, "🚨 Highest Risk Regions")
        st.plotly_chart(fig, use_container_width=True)

# ======================
# NEW DATA EXPLORER SECTION
# ======================
elif current_section == "explorer":
    st.markdown('<h1 class="section-header">📊 Interactive Data Explorer</h1>', unsafe_allow_html=True)
    
    # Enhanced filtering options
    st.markdown("### 🔍 Advanced Filters")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        attack_types = ['All'] + sorted(filtered_df['attacktype'].unique().tolist())
        attack_type_filter = st.selectbox("🎯 Attack Type", attack_types)
        
        weapons = ['All'] + sorted(filtered_df['weapon'].unique().tolist())
        weapon_filter = st.selectbox("🔫 Weapon Type", weapons)
    
    with col2:
        groups = ['All'] + sorted([g for g in filtered_df['group'].unique() if g != 'Unknown'])
        group_filter = st.selectbox("👥 Organization", groups)
        
        countries = ['All'] + sorted(filtered_df['country.1'].unique().tolist())
        country_filter = st.selectbox("🌍 Country", countries)
    
    with col3:
        casualty_range = st.slider(
            "💀 Casualty Range",
            0, int(filtered_df['total_casualities'].max()),
            (0, int(filtered_df['total_casualities'].max()))
        )
        
        # Success filter if available
        if 'success' in filtered_df.columns:
            success_filter = st.selectbox("✅ Success Status", ['All', 'Successful', 'Failed'])
        else:
            success_filter = 'All'
    
    # Apply explorer filters
    explorer_df = filtered_df.copy()
    
    if attack_type_filter != 'All':
        explorer_df = explorer_df[explorer_df['attacktype'] == attack_type_filter]
    if weapon_filter != 'All':
        explorer_df = explorer_df[explorer_df['weapon'] == weapon_filter]
    if group_filter != 'All':
        explorer_df = explorer_df[explorer_df['group'] == group_filter]
    if country_filter != 'All':
        explorer_df = explorer_df[explorer_df['country.1'] == country_filter]
    
    explorer_df = explorer_df[
        (explorer_df['total_casualities'] >= casualty_range[0]) &
        (explorer_df['total_casualities'] <= casualty_range[1])
    ]
    
    if success_filter != 'All' and 'success' in explorer_df.columns:
        success_value = 1 if success_filter == 'Successful' else 0
        explorer_df = explorer_df[explorer_df['success'] == success_value]
    
    # Display filtered results summary
    st.markdown(f"### 📊 Filtered Results: {len(explorer_df):,} incidents")
    
    if not explorer_df.empty:
        # Quick stats for filtered data
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Incidents", f"{len(explorer_df):,}")
        with col2:
            st.metric("Total Casualties", f"{explorer_df['total_casualities'].sum():,}")
        with col3:
            st.metric("Avg Casualties", f"{explorer_df['total_casualities'].mean():.1f}")
        with col4:
            st.metric("Countries Affected", f"{explorer_df['country.1'].nunique()}")
        
        # Interactive data table with search and sort
        st.markdown("### 🔍 Detailed Records")
        
        # Select columns to display
        display_cols = st.multiselect(
            "Select columns to display:",
            options=['year', 'month', 'country.1', 'region.1', 'attacktype', 'weapon', 'group', 'total_casualities'],
            default=['year', 'country.1', 'region.1', 'attacktype', 'weapon', 'group', 'total_casualities']
        )
        
        if display_cols:
            # Sort options
            sort_col = st.selectbox("Sort by:", display_cols, index=len(display_cols)-1)
            sort_order = st.radio("Sort order:", ['Descending', 'Ascending'], horizontal=True)
            
            # Apply sorting
            ascending = True if sort_order == 'Ascending' else False
            display_df = explorer_df[display_cols].sort_values(sort_col, ascending=ascending)
            
            # Display with pagination
            page_size = st.selectbox("Records per page:", [25, 50, 100, 200], index=1)
            
            # Calculate pagination
            total_rows = len(display_df)
            total_pages = (total_rows + page_size - 1) // page_size
            
            if total_pages > 1:
                page_num = st.selectbox(f"Page (1-{total_pages}):", range(1, total_pages + 1))
                start_idx = (page_num - 1) * page_size
                end_idx = start_idx + page_size
                display_df = display_df.iloc[start_idx:end_idx]
            
            st.dataframe(display_df, use_container_width=True, height=600)
            
            # Export option
            if st.button("📥 Export Filtered Data"):
                csv = explorer_df.to_csv(index=False)
                st.download_button(
                    label="Download CSV",
                    data=csv,
                    file_name=f"terrorism_data_filtered_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                    mime="text/csv"
                )
        
    else:
        st.warning("⚠️ No data matches the current filter criteria. Please adjust your filters.")

# ======================
# ENHANCED FOOTER
# ======================
st.markdown("---")
st.markdown(f"""
<div class="footer">
    <h3>🕵️ Global Terrorism Intelligence Dashboard</h3>
    <p><strong>Data-Driven Security Analytics & Intelligence</strong></p>
    <div style="margin: 1rem 0;">
        <span>📊 Records Analyzed: {len(filtered_df):,}</span> | 
        <span>⏱️ Analysis Period: {year_range[0]}-{year_range[1]}</span> | 
        <span>🌍 Regions: {len(selected_regions)}</span>
    </div>
    <p style="font-size: 0.9em; opacity: 0.8;">
        Built with Streamlit & Plotly | Enhanced for Portfolio Excellence<br>
        Last Updated: {datetime.now().strftime('%B %d, %Y at %H:%M UTC')}
    </p>
</div>
""", unsafe_allow_html=True)
>>>>>>> 606dbce2bf5e4bf0d864bc2c0b51ddd5ed7ca597
