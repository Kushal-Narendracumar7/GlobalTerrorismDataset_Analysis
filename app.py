import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np
from datetime import datetime
import plotly.figure_factory as ff

# ======================
# PAGE CONFIG & STYLING
# ======================
st.set_page_config(
    page_title="Global Terrorism Analytics",
    page_icon="🕵️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for modern styling
st.markdown("""
<style>
    .main > div {
        padding-top: 2rem;
    }
    .stMetric {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 1rem;
        border-radius: 10px;
        color: white;
    }
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 12px;
        box-shadow: 0 4px 6px rgba(0, 0, 0, 0.1);
        border-left: 4px solid #667eea;
        margin-bottom: 1rem;
    }
    .section-header {
        font-size: 2rem;
        font-weight: 700;
        color: #2c3e50;
        margin-bottom: 0.5rem;
        border-bottom: 3px solid #667eea;
        padding-bottom: 0.5rem;
    }
    .insight-box {
        background: linear-gradient(135deg,#667eea 0%, #764ba2 100%);
        padding: 1.5rem;
        border-radius: 12px;
        margin: 1rem 0;
        border-left: 4px solid #667eea;
    }
    .sidebar .sidebar-content {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
    }
    .stSelectbox > div > div {
        background-color: white;
        border-radius: 8px;
        color: #2c3e50 !important;
    }
    
    /* Fix text visibility in all input elements */
    .stSelectbox label {
        color: white !important;
        font-weight: 600;
    }
    
    .stSelectbox > div > div > div {
        color: #2c3e50 !important;
    }
    
    .stMultiSelect label {
        color: white !important;
        font-weight: 600;
    }
    
    .stMultiSelect > div > div {
        background-color: white;
        border-radius: 8px;
    }
    
    .stMultiSelect > div > div > div {
        color: #2c3e50 !important;
    }
    
    .stSlider label {
        color: white !important;
        font-weight: 600;
    }
    
    .stSlider > div > div > div {
        color: #2c3e50 !important;
    }
    
    /* Fix dropdown options */
    .stSelectbox div[data-baseweb="select"] > div {
        background-color: white;
        color: #2c3e50 !important;
    }
    
    /* Fix multiselect options */
    .stMultiSelect div[data-baseweb="select"] > div {
        background-color: white;
        color: #2c3e50 !important;
    }
    
    /* Fix radio button text */
    .stRadio label {
        color: white !important;
        font-weight: 600;
    }
    
    .stRadio > div {
        color: white !important;
    }
</style>
""", unsafe_allow_html=True)

# ======================
# LOAD AND PREPROCESS DATA
# ======================
@st.cache_data
def load_and_process_data():
    try:
        df = pd.read_csv("preprocessed_globalterrorismDB.csv")
        
        # Enhanced preprocessing
        labels = ['1970s', '1980s', '1990s', '2000s', '2010s']
        bins = [1969, 1979, 1989, 1999, 2009, 2017]
        df['decade'] = pd.cut(df['year'], bins=bins, labels=labels)
        
        # Clean month data
        df = df[df['month'] != 0]
        df['month_name'] = pd.to_datetime(df['month'], format='%m').dt.month_name()
        
        # Create additional metrics
        df['casualties_category'] = pd.cut(
            df['total_casualities'], 
            bins=[0, 1, 10, 50, float('inf')], 
            labels=['Low', 'Medium', 'High', 'Extreme']
        )
        
        return df
    except Exception as e:
        st.error(f"Error loading data: {e}")
        return pd.DataFrame()

df = load_and_process_data()

# ======================
# SIDEBAR NAVIGATION
# ======================
st.sidebar.markdown("""
<div style="text-align: center; padding: 2rem 0;">
    <h1 style="color: white; font-size: 2.5rem; margin: 0;"></h1>
    <h2 style="color: white; margin: 0.5rem 0;">Global Terrorism</h2>
    <p style="color: #e8e8e8; margin: 0;">Intelligence Dashboard</p>
</div>
""", unsafe_allow_html=True)

analysis_options = {
    "📊 Executive Overview": "overview",
    "📈 Temporal Analysis": "temporal", 
    "🗺️ Geographic Intelligence": "geographic",
    "⚔️ Attack Methodology": "methodology",
    "👥 Group Dynamics": "groups",
    "📋 Detailed Analytics": "detailed"
}

selected_section = st.sidebar.selectbox(
    "Select Analysis Module",
    list(analysis_options.keys()),
    index=0
)

current_section = analysis_options[selected_section]

# Add filters in sidebar
st.sidebar.markdown("### 🎛️ Filters")
year_range = st.sidebar.slider(
    "Year Range", 
    int(df['year'].min()), 
    int(df['year'].max()), 
    (int(df['year'].min()), int(df['year'].max()))
)

selected_regions = st.sidebar.multiselect(
    "Regions",
    df['region.1'].unique(),
    default=df['region.1'].unique()
)

# Filter data based on sidebar selections
filtered_df = df[
    (df['year'] >= year_range[0]) & 
    (df['year'] <= year_range[1]) &
    (df['region.1'].isin(selected_regions))
]

# ======================
# EXECUTIVE OVERVIEW
# ======================
if current_section == "overview":
    st.markdown('<h1 class="section-header">Executive Intelligence Overview</h1>', unsafe_allow_html=True)
    
    # Key Metrics Row
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        total_attacks = len(filtered_df)
        st.metric("Total Incidents", f"{total_attacks:,}", delta=None)
    
    with col2:
        total_casualties = filtered_df['total_casualities'].sum()
        st.metric("Total Casualties", f"{total_casualties:,}", delta=None)
    
    with col3:
        active_groups = filtered_df['group'].nunique()
        st.metric("Active Groups", f"{active_groups:,}", delta=None)
    
    with col4:
        affected_countries = filtered_df['country.1'].nunique()
        st.metric("Affected Countries", f"{affected_countries:,}", delta=None)
    
    # Insights Box
    st.markdown("""
    <div class="insight-box">
        <h3>🎯 Key Insights</h3>
        <ul>
            <li><b>Peak Activity Period:</b> Terrorism incidents showed significant escalation in the 2010s</li>
            <li><b>Geographic Concentration:</b> Middle East and South Asia account for majority of incidents</li>
            <li><b>Methodology Shift:</b> Evolution from conventional bombings to diverse attack vectors</li>
            <li><b>Casualty Trends:</b> Increasing lethality per incident in recent decades</li>
        </ul>
    </div>
    """, unsafe_allow_html=True)
    
    # Overview Charts
    col1, col2 = st.columns(2)
    
    with col1:
        # Decade-wise trend
        decade_data = filtered_df.groupby('decade').size().reset_index(name='count')
        fig = px.bar(
            decade_data, x='decade', y='count',
            title="📊 Incidents by Decade",
            color='count',
            color_continuous_scale="Viridis",
            template="plotly_white"
        )
        fig.update_layout(
            font=dict(family="Inter, sans-serif"),
            title_font_size=16,
            showlegend=False
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Top regions pie chart
        region_data = filtered_df['region.1'].value_counts().head(6)
        fig = px.pie(
            values=region_data.values, 
            names=region_data.index,
            title="🌍 Regional Distribution (Top 6)",
            color_discrete_sequence=px.colors.qualitative.Set3,
            template="plotly_white"
        )
        fig.update_layout(font=dict(family="Inter, sans-serif"), title_font_size=16)
        st.plotly_chart(fig, use_container_width=True)

# ======================
# TEMPORAL ANALYSIS
# ======================
elif current_section == "temporal":
    st.markdown('<h1 class="section-header">Temporal Intelligence Analysis</h1>', unsafe_allow_html=True)
    
    # Year-over-year trend
    yearly_data = filtered_df.groupby('year').agg({
        'year': 'count',
        'total_casualities': 'sum'
    }).rename(columns={'year': 'incidents'}).reset_index()
    
    fig = make_subplots(
        rows=2, cols=1,
        subplot_titles=('📈 Incidents Over Time', '💀 Casualties Over Time'),
        vertical_spacing=0.1
    )
    
    fig.add_trace(
        go.Scatter(
            x=yearly_data['year'], 
            y=yearly_data['incidents'],
            mode='lines+markers',
            name='Incidents',
            line=dict(color='#667eea', width=3),
            marker=dict(size=6)
        ), row=1, col=1
    )
    
    fig.add_trace(
        go.Scatter(
            x=yearly_data['year'], 
            y=yearly_data['total_casualities'],
            mode='lines+markers',
            name='Casualties',
            line=dict(color='#f093fb', width=3),
            marker=dict(size=6)
        ), row=2, col=1
    )
    
    fig.update_layout(
        height=600,
        template="plotly_white",
        font=dict(family="Inter, sans-serif"),
        showlegend=False
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Monthly patterns
    col1, col2 = st.columns(2)
    
    with col1:
        monthly_data = filtered_df.groupby('month_name').size().reset_index(name='count')
        month_order = ['January', 'February', 'March', 'April', 'May', 'June',
                      'July', 'August', 'September', 'October', 'November', 'December']
        monthly_data['month_name'] = pd.Categorical(monthly_data['month_name'], categories=month_order)
        monthly_data = monthly_data.sort_values('month_name')
        
        fig = px.bar(
            monthly_data, x='month_name', y='count',
            title="📅 Seasonal Patterns",
            color='count',
            color_continuous_scale="Plasma",
            template="plotly_white"
        )
        fig.update_layout(
            font=dict(family="Inter, sans-serif"),
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Casualty severity over time
        severity_data = filtered_df.groupby(['decade', 'casualties_category']).size().reset_index(name='count')
        fig = px.bar(
            severity_data, x='decade', y='count', 
            color='casualties_category',
            title="⚠️ Casualty Severity Trends",
            color_discrete_sequence=px.colors.sequential.Reds_r,
            template="plotly_white"
        )
        fig.update_layout(font=dict(family="Inter, sans-serif"))
        st.plotly_chart(fig, use_container_width=True)

# ======================
# GEOGRAPHIC INTELLIGENCE
# ======================
elif current_section == "geographic":
    st.markdown('<h1 class="section-header">Geographic Intelligence</h1>', unsafe_allow_html=True)
    
    # World map
    country_stats = filtered_df.groupby('country.1').agg({
        'country.1': 'count',
        'total_casualities': 'sum',
        'latitude': 'mean',
        'longitude': 'mean'
    }).rename(columns={'country.1': 'incidents'}).reset_index()
    
    fig = px.scatter_mapbox(
        country_stats,
        lat='latitude', lon='longitude',
        size='incidents', color='total_casualities',
        hover_name='country.1',
        hover_data={'incidents': True, 'total_casualities': True},
        title="🗺️ Global Terrorism Hotspots",
        size_max=20,
        color_continuous_scale="Reds",
        template="plotly_white"
    )
    
    fig.update_layout(
        mapbox_style="carto-positron",
        mapbox_zoom=1,
        height=500,
        font=dict(family="Inter, sans-serif")
    )
    
    st.plotly_chart(fig, use_container_width=True)
    
    # Regional analysis
    col1, col2 = st.columns(2)
    
    with col1:
        region_stats = filtered_df.groupby('region.1').agg({
            'region.1': 'count',
            'total_casualities': 'mean'
        }).rename(columns={'region.1': 'incidents', 'total_casualities': 'avg_casualties'}).reset_index()
        
        fig = px.scatter(
            region_stats, x='incidents', y='avg_casualties',
            size='incidents', color='avg_casualties',
            hover_name='region.1',
            title="📊 Regional Risk Assessment",
            color_continuous_scale="Viridis",
            template="plotly_white"
        )
        fig.update_layout(font=dict(family="Inter, sans-serif"))
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        top_countries = filtered_df['country.1'].value_counts().head(10).reset_index()
        fig = px.bar(
            top_countries, x='count', y='country.1',
            title="🏴 Most Affected Countries",
            orientation='h',
            color='count',
            color_continuous_scale="Oranges",
            template="plotly_white"
        )
        fig.update_layout(font=dict(family="Inter, sans-serif"))
        st.plotly_chart(fig, use_container_width=True)

# ======================
# ATTACK METHODOLOGY
# ======================
elif current_section == "methodology":
    st.markdown('<h1 class="section-header">Attack Methodology Analysis</h1>', unsafe_allow_html=True)
    
    col1, col2 = st.columns(2)
    
    with col1:
        attack_data = filtered_df['attacktype'].value_counts().reset_index()
        fig = px.pie(
            attack_data, values='count', names='attacktype',
            title="💣 Attack Type Distribution",
            color_discrete_sequence=px.colors.qualitative.Set2,
            template="plotly_white"
        )
        fig.update_layout(font=dict(family="Inter, sans-serif"))
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        weapon_data = filtered_df['weapon'].value_counts().head(8).reset_index()
        fig = px.bar(
            weapon_data, x='weapon', y='count',
            title="🔫 Weapon Preferences",
            color='count',
            color_continuous_scale="Reds",
            template="plotly_white"
        )
        fig.update_layout(
            font=dict(family="Inter, sans-serif"),
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Evolution of attack types over decades
    evolution_data = filtered_df.groupby(['decade', 'attacktype']).size().reset_index(name='count')
    fig = px.bar(
        evolution_data, x='decade', y='count', 
        color='attacktype',
        title="📈 Evolution of Attack Methodologies",
        template="plotly_white",
        color_discrete_sequence=px.colors.qualitative.Pastel
    )
    fig.update_layout(font=dict(family="Inter, sans-serif"))
    st.plotly_chart(fig, use_container_width=True)

# ======================
# GROUP DYNAMICS
# ======================
elif current_section == "groups":
    st.markdown('<h1 class="section-header">Group Dynamics & Networks</h1>', unsafe_allow_html=True)
    
    # Top groups analysis
    top_groups = filtered_df['group'].value_counts().head(15).reset_index()
    
    fig = px.treemap(
        top_groups, path=['group'], values='count',
        title="👥 Most Active Organizations",
        color='count',
        color_continuous_scale="Viridis",
        template="plotly_white"
    )
    fig.update_layout(
        font=dict(family="Inter, sans-serif"),
        height=500
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Group activity over time
    col1, col2 = st.columns(2)
    
    with col1:
        group_casualties = filtered_df.groupby('group')['total_casualities'].sum().sort_values(ascending=False).head(10).reset_index()
        fig = px.bar(
            group_casualties, x='total_casualities', y='group',
            title="💀 Deadliest Organizations",
            orientation='h',
            color='total_casualities',
            color_continuous_scale="Reds",
            template="plotly_white"
        )
        fig.update_layout(font=dict(family="Inter, sans-serif"))
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        # Group regional presence
        top_5_groups = filtered_df['group'].value_counts().head(5).index
        group_region_data = filtered_df[filtered_df['group'].isin(top_5_groups)].groupby(['group', 'region.1']).size().reset_index(name='count')
        
        fig = px.bar(
            group_region_data, x='group', y='count',
            color='region.1',
            title="🌍 Group Regional Presence",
            template="plotly_white",
            color_discrete_sequence=px.colors.qualitative.Set3
        )
        fig.update_layout(
            font=dict(family="Inter, sans-serif"),
            xaxis_tickangle=-45
        )
        st.plotly_chart(fig, use_container_width=True)

# ======================
# DETAILED ANALYTICS
# ======================
elif current_section == "detailed":
    st.markdown('<h1 class="section-header">Advanced Analytics</h1>', unsafe_allow_html=True)
    
    # Correlation analysis
    numeric_cols = ['year', 'month', 'total_casualities', 'latitude', 'longitude']
    corr_data = filtered_df[numeric_cols].corr()
    
    fig = px.imshow(
        corr_data,
        title="📊 Correlation Matrix",
        color_continuous_scale="RdBu",
        template="plotly_white"
    )
    fig.update_layout(font=dict(family="Inter, sans-serif"))
    st.plotly_chart(fig, use_container_width=True)
    
    # Statistical summary
    st.markdown("### 📈 Statistical Summary")
    summary_stats = filtered_df[['total_casualities', 'year']].describe()
    st.dataframe(summary_stats, use_container_width=True)
    
    # Advanced filtering options
    st.markdown("### 🔍 Data Explorer")
    
    col1, col2 = st.columns(2)
    with col1:
        attack_type_filter = st.selectbox("Attack Type", ['All'] + list(filtered_df['attacktype'].unique()))
    with col2:
        weapon_filter = st.selectbox("Weapon Type", ['All'] + list(filtered_df['weapon'].unique()))
    
    # Apply additional filters
    explorer_df = filtered_df.copy()
    if attack_type_filter != 'All':
        explorer_df = explorer_df[explorer_df['attacktype'] == attack_type_filter]
    if weapon_filter != 'All':
        explorer_df = explorer_df[explorer_df['weapon'] == weapon_filter]
    
    st.dataframe(
        explorer_df[['year', 'country.1', 'region.1', 'attacktype', 'weapon', 'group', 'total_casualities']].head(100),
        use_container_width=True
    )

# ======================
# FOOTER
# ======================
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #7f8c8d; padding: 2rem;">
    <p>Global Terrorism Intelligence Dashboard | Data-Driven Security Analytics</p>
    <p>Built with Streamlit & Plotly | Designed for Portfolio Excellence</p>
</div>
""", unsafe_allow_html=True)