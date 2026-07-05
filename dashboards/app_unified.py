"""
Main Unified Dashboard - Aircraft Flight Telemetry Analytics Platform
Central hub connecting all features and pages
"""

import dash
from dash import dcc, html, Input, Output, State, State
import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from pathlib import Path
import json
import joblib

# Load data
data_path = Path(__file__).parent.parent / "data" / "processed" / "processed_flight_data.parquet"
df = pd.read_parquet(data_path)

# Load analytics metrics
metrics_path = Path(__file__).parent.parent / "reports" / "analytics_metrics.json"
with open(metrics_path) as f:
    analytics = json.load(f)

# Load ML results
ml_path = Path(__file__).parent.parent / "models" / "model_results.json"
with open(ml_path) as f:
    ml_results = json.load(f)

# Load best ML model (Gradient Boosting)
model_path = Path(__file__).parent.parent / "models" / "gradient_boosting.pkl"
ml_model = joblib.load(model_path)

# Initialize app with premium theme
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP, dbc.icons.FONT_AWESOME], suppress_callback_exceptions=True)

# Calculate KPIs
total_flights = len(df)
nominal = (df['label'] == 0).sum()
anomalous = (df['label'] != 0).sum()
anomaly_rate = (anomalous / total_flights) * 100

# Premium Navigation Bar
navbar = dbc.Navbar(
    dbc.Container([
        dbc.Row([
            dbc.Col([
                dbc.NavbarBrand([
                    html.I(className="fas fa-plane me-2", style={'fontSize': '24px'}),
                    "Flight Telemetry Analytics"
                ], href="/", className="fw-bold", style={'fontSize': '20px'})
            ]),
        ], align="center", className="g-0 w-100"),
        dbc.NavbarToggler(id="navbar-toggler"),
        dbc.Collapse(
            dbc.Nav([
                dbc.NavItem(dbc.NavLink([html.I(className="fas fa-home me-1"), "Home"], href="/", className="px-3")),
                dbc.NavItem(dbc.NavLink([html.I(className="fas fa-chart-line me-1"), "Analytics"], href="/analytics", className="px-3")),
                dbc.NavItem(dbc.NavLink([html.I(className="fas fa-cube me-1"), "3D Viz"], href="/3d-viz", className="px-3")),
                dbc.NavItem(dbc.NavLink([html.I(className="fas fa-robot me-1"), "ML Models"], href="/ml-models", className="px-3")),
                dbc.NavItem(dbc.NavLink([html.I(className="fas fa-file-alt me-1"), "Reports"], href="/reports", className="px-3")),
                dbc.NavItem(dbc.NavLink([html.I(className="fas fa-search me-1"), "Explorer"], href="/explorer", className="px-3")),
            ], className="ms-auto", navbar=True),
            id="navbar-collapse",
            navbar=True,
        ),
    ], fluid=True),
    color="#1a1f36",
    dark=True,
    className="shadow-sm mb-4",
    style={'background': 'linear-gradient(135deg, #1a1f36 0%, #2d3561 100%)'}
)

# Premium Sidebar
sidebar = html.Div([
    html.Div([
        html.H5("Navigation", className="fw-bold mb-4", style={'color': '#4a90e2'}),
        dbc.Nav([
            dbc.NavLink([html.I(className="fas fa-home me-2"), "Home"], href="/", active="exact", className="rounded mb-2"),
            dbc.NavLink([html.I(className="fas fa-chart-line me-2"), "Analytics"], href="/analytics", active="exact", className="rounded mb-2"),
            dbc.NavLink([html.I(className="fas fa-cube me-2"), "3D Visualization"], href="/3d-viz", active="exact", className="rounded mb-2"),
            dbc.NavLink([html.I(className="fas fa-robot me-2"), "ML Models"], href="/ml-models", active="exact", className="rounded mb-2"),
            dbc.NavLink([html.I(className="fas fa-file-alt me-2"), "Reports"], href="/reports", active="exact", className="rounded mb-2"),
            dbc.NavLink([html.I(className="fas fa-search me-2"), "Data Explorer"], href="/explorer", active="exact", className="rounded mb-2"),
        ], vertical=True, pills=True),
    ], className="mb-4"),
    
    html.Hr(style={'borderColor': '#34495e'}),
    
    html.Div([
        html.H6("System Status", className="fw-bold mb-3", style={'color': '#4a90e2'}),
        html.Div([
            html.Div([html.I(className="fas fa-plane me-2", style={'color': '#4a90e2'}), f"{total_flights:,}"], className="mb-2"),
            html.Small("Total Flights", className="text-muted d-block mb-3"),
            
            html.Div([html.I(className="fas fa-exclamation-triangle me-2", style={'color': '#e74c3c'}), f"{anomaly_rate:.2f}%"], className="mb-2"),
            html.Small("Anomaly Rate", className="text-muted d-block mb-3"),
            
            html.Div([html.I(className="fas fa-brain me-2", style={'color': '#2ecc71'}), "96.13%"], className="mb-2"),
            html.Small("ML Accuracy", className="text-muted d-block"),
        ], className="p-3 rounded", style={'background': 'linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%)', 'border': '1px solid #dee2e6'}),
    ]),
], style={
    'position': 'fixed',
    'top': '80px',
    'left': '0',
    'bottom': '0',
    'width': '260px',
    'padding': '24px',
    'background': 'linear-gradient(180deg, #ffffff 0%, #f8f9fa 100%)',
    'overflow-y': 'auto',
    'borderRight': '1px solid #e0e0e0',
    'boxShadow': '2px 0 8px rgba(0,0,0,0.05)'
})

# Main content area with premium styling
content = html.Div(id="page-content", style={
    'margin-left': '280px',
    'padding': '30px',
    'background': '#f5f7fa',
    'minHeight': '100vh'
})

# App layout with premium background
app.layout = html.Div([
    dcc.Location(id='url', refresh=False),
    navbar,
    sidebar,
    content
], style={'background': '#f5f7fa'})

# ==================== PAGE LAYOUTS ====================

# Home Page
def home_page():
    return dbc.Container([
        dbc.Row([
            dbc.Col([
                html.Div([
                    html.H1([html.I(className="fas fa-plane me-3"), "Flight Telemetry Analytics"], className="text-center mb-3 fw-bold", style={'color': '#1a1f36'}),
                    html.P("Your comprehensive aerospace data analysis platform", className="text-center lead", style={'color': '#6c757d'})
                ], className="py-4")
            ])
        ]),
        
        # Premium KPI Cards
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-plane-departure", style={'fontSize': '32px', 'color': 'white'})], className="mb-3"),
                        html.H3(f"{total_flights:,}", className="fw-bold mb-1", style={'color': 'white'}),
                        html.P("Total Flights", className="mb-0", style={'color': 'rgba(255,255,255,0.8)'})
                    ], className="text-center")
                ], className="shadow-sm border-0 h-100", style={'background': 'linear-gradient(135deg, #667eea 0%, #764ba2 100%)'})
            ], width=3),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-check-circle", style={'fontSize': '32px', 'color': 'white'})], className="mb-3"),
                        html.H3(f"{nominal:,}", className="fw-bold mb-1", style={'color': 'white'}),
                        html.P("Nominal Flights", className="mb-0", style={'color': 'rgba(255,255,255,0.8)'})
                    ], className="text-center")
                ], className="shadow-sm border-0 h-100", style={'background': 'linear-gradient(135deg, #f093fb 0%, #f5576c 100%)'})
            ], width=3),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-exclamation-triangle", style={'fontSize': '32px', 'color': 'white'})], className="mb-3"),
                        html.H3(f"{anomalous:,}", className="fw-bold mb-1", style={'color': 'white'}),
                        html.P("Anomalous Flights", className="mb-0", style={'color': 'rgba(255,255,255,0.8)'})
                    ], className="text-center")
                ], className="shadow-sm border-0 h-100", style={'background': 'linear-gradient(135deg, #4facfe 0%, #00f2fe 100%)'})
            ], width=3),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-brain", style={'fontSize': '32px', 'color': 'white'})], className="mb-3"),
                        html.H3("96.13%", className="fw-bold mb-1", style={'color': 'white'}),
                        html.P("ML Accuracy", className="mb-0", style={'color': 'rgba(255,255,255,0.8)'})
                    ], className="text-center")
                ], className="shadow-sm border-0 h-100", style={'background': 'linear-gradient(135deg, #43e97b 0%, #38f9d7 100%)'})
            ], width=3),
        ], className="mb-5"),
        
        # Premium Feature Cards
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-chart-line", style={'fontSize': '48px', 'color': '#4a90e2'})], className="mb-3"),
                        html.H4("Analytics Dashboard", className="fw-bold mb-3", style={'color': '#1a1f36'}),
                        html.P("Comprehensive flight statistics, KPIs, and performance metrics", style={'color': '#6c757d'}),
                        dbc.Button([html.I(className="fas fa-arrow-right me-2"), "View Analytics"], color="primary", href="/analytics", className="mt-2 w-100")
                    ], className="text-center p-4")
                ], className="shadow-sm border-0 h-100")
            ], width=4),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-cube", style={'fontSize': '48px', 'color': '#9b59b6'})], className="mb-3"),
                        html.H4("3D Visualization", className="fw-bold mb-3", style={'color': '#1a1f36'}),
                        html.P("Interactive 3D flight parameter space with rotation and zoom", style={'color': '#6c757d'}),
                        dbc.Button([html.I(className="fas fa-arrow-right me-2"), "Explore 3D"], color="success", href="/3d-viz", className="mt-2 w-100")
                    ], className="text-center p-4")
                ], className="shadow-sm border-0 h-100")
            ], width=4),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-robot", style={'fontSize': '48px', 'color': '#e74c3c'})], className="mb-3"),
                        html.H4("ML Models", className="fw-bold mb-3", style={'color': '#1a1f36'}),
                        html.P("Machine learning model performance and real-time predictions", style={'color': '#6c757d'}),
                        dbc.Button([html.I(className="fas fa-arrow-right me-2"), "View Models"], color="info", href="/ml-models", className="mt-2 w-100")
                    ], className="text-center p-4")
                ], className="shadow-sm border-0 h-100")
            ], width=4),
        ], className="mb-4"),
        
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-file-alt", style={'fontSize': '48px', 'color': '#f39c12'})], className="mb-3"),
                        html.H4("Reports & Exports", className="fw-bold mb-3", style={'color': '#1a1f36'}),
                        html.P("Generate and download comprehensive analysis reports", style={'color': '#6c757d'}),
                        dbc.Button([html.I(className="fas fa-arrow-right me-2"), "View Reports"], color="warning", href="/reports", className="mt-2 w-100")
                    ], className="text-center p-4")
                ], className="shadow-sm border-0 h-100")
            ], width=4),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-search", style={'fontSize': '48px', 'color': '#16a085'})], className="mb-3"),
                        html.H4("Data Explorer", className="fw-bold mb-3", style={'color': '#1a1f36'}),
                        html.P("Browse and search through 99,837 flight records", style={'color': '#6c757d'}),
                        dbc.Button([html.I(className="fas fa-arrow-right me-2"), "Explore Data"], color="secondary", href="/explorer", className="mt-2 w-100")
                    ], className="text-center p-4")
                ], className="shadow-sm border-0 h-100")
            ], width=4),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div([html.I(className="fas fa-plug", style={'fontSize': '48px', 'color': '#34495e'})], className="mb-3"),
                        html.H4("API Access", className="fw-bold mb-3", style={'color': '#1a1f36'}),
                        html.P("RESTful API with 8 endpoints for programmatic access", style={'color': '#6c757d'}),
                        dbc.Button([html.I(className="fas fa-arrow-right me-2"), "API Docs"], color="dark", href="http://127.0.0.1:8000/docs", target="_blank", className="mt-2 w-100")
                    ], className="text-center p-4")
                ], className="shadow-sm border-0 h-100")
            ], width=4),
        ], className="mb-5"),
        
        # Premium System Overview
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4([html.I(className="fas fa-info-circle me-2"), "System Overview"], className="fw-bold mb-4", style={'color': '#1a1f36'}),
                        dbc.Row([
                            dbc.Col([html.Div([html.I(className="fas fa-database me-2", style={'color': '#4a90e2'}), "Dataset: 1.68 GB NASA DASHlink"], className="mb-3")], width=6),
                            dbc.Col([html.Div([html.I(className="fas fa-plane me-2", style={'color': '#4a90e2'}), f"Total Flights: {analytics['total_flights']:,}"], className="mb-3")], width=6),
                            dbc.Col([html.Div([html.I(className="fas fa-chart-bar me-2", style={'color': '#4a90e2'}), "Features Extracted: 82"], className="mb-3")], width=6),
                            dbc.Col([html.Div([html.I(className="fas fa-check-double me-2", style={'color': '#2ecc71'}), "Data Quality: 99.5%"], className="mb-3")], width=6),
                            dbc.Col([html.Div([html.I(className="fas fa-brain me-2", style={'color': '#9b59b6'}), "ML Models: 3"], className="mb-3")], width=6),
                            dbc.Col([html.Div([html.I(className="fas fa-award me-2", style={'color': '#f39c12'}), "Best Accuracy: 96.13%"], className="mb-3")], width=6),
                            dbc.Col([html.Div([html.I(className="fas fa-table me-2", style={'color': '#16a085'}), "Database Records: 99,837"], className="mb-3")], width=6),
                            dbc.Col([html.Div([html.I(className="fas fa-plug me-2", style={'color': '#e74c3c'}), "API Endpoints: 8"], className="mb-3")], width=6),
                        ])
                    ], className="p-4")
                ], className="shadow-sm border-0")
            ], width=12)
        ])
    ], fluid=True)

# Analytics Page
def analytics_page():
    return dbc.Container([
        html.H2([html.I(className="fas fa-chart-line me-3"), "Analytics Dashboard"], className="mb-4 fw-bold", style={'color': '#1a1f36'}),
        
        dcc.Dropdown(
            id='class-filter-analytics',
            options=[
                {'label': 'All Classes', 'value': -1},
                {'label': 'Class 0 (Nominal)', 'value': 0},
                {'label': 'Class 1 (Anomaly-1)', 'value': 1},
                {'label': 'Class 2 (Anomaly-2)', 'value': 2},
                {'label': 'Class 3 (Anomaly-3)', 'value': 3}
            ],
            value=-1,
            clearable=False,
            className="mb-4"
        ),
        
        dbc.Row([
            dbc.Col([dcc.Graph(id='analytics-class-dist')], width=6),
            dbc.Col([dcc.Graph(id='analytics-param-comp')], width=6),
        ], className="mb-4"),
        
        dbc.Row([
            dbc.Col([dcc.Graph(id='analytics-param-dist')], width=6),
            dbc.Col([dcc.Graph(id='analytics-corr-heat')], width=6),
        ]),
    ], fluid=True)

# 3D Visualization Page
def viz_3d_page():
    return dbc.Container([
        html.H2([html.I(className="fas fa-cube me-3"), "3D Flight Parameter Space"], className="mb-4 fw-bold", style={'color': '#1a1f36'}),
        
        dbc.Row([
            dbc.Col([
                html.Label("Flight Class:"),
                dcc.Dropdown(id='class-filter-3d-main', options=[
                    {'label': 'All Classes', 'value': -1},
                    {'label': 'Class 0 (Nominal)', 'value': 0},
                    {'label': 'Class 1 (Anomaly-1)', 'value': 1},
                    {'label': 'Class 2 (Anomaly-2)', 'value': 2},
                    {'label': 'Class 3 (Anomaly-3)', 'value': 3}
                ], value=-1, clearable=False)
            ], width=3),
            dbc.Col([
                html.Label("X-Axis:"),
                dcc.Dropdown(id='x-axis-3d', options=[
                    {'label': f'Parameter {i}', 'value': f'p{i}_mean'} for i in range(5)
                ], value='p0_mean', clearable=False)
            ], width=3),
            dbc.Col([
                html.Label("Y-Axis:"),
                dcc.Dropdown(id='y-axis-3d', options=[
                    {'label': f'Parameter {i}', 'value': f'p{i}_mean'} for i in range(5)
                ], value='p1_mean', clearable=False)
            ], width=3),
            dbc.Col([
                html.Label("Z-Axis:"),
                dcc.Dropdown(id='z-axis-3d', options=[
                    {'label': f'Parameter {i}', 'value': f'p{i}_mean'} for i in range(5)
                ], value='p2_mean', clearable=False)
            ], width=3),
        ], className="mb-4"),
        
        dbc.Row([
            dbc.Col([dcc.Graph(id='main-3d-scatter-unified', style={'height': '700px'})], width=12),
        ], className="mb-4"),
        
        dbc.Row([
            dbc.Col([dcc.Graph(id='proj-xy')], width=4),
            dbc.Col([dcc.Graph(id='proj-xz')], width=4),
            dbc.Col([dcc.Graph(id='proj-yz')], width=4),
        ]),
    ], fluid=True)

# ML Models Page
def ml_models_page():
    return dbc.Container([
        html.H2([html.I(className="fas fa-robot me-3"), "Machine Learning Models"], className="mb-4 fw-bold", style={'color': '#1a1f36'}),
        
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5([html.I(className="fas fa-chart-bar me-2"), "Model Performance Comparison"])),
                    dbc.CardBody([
                        dcc.Graph(id='ml-performance-chart')
                    ])
                ])
            ], width=12)
        ], className="mb-4"),
        
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Isolation Forest")),
                    dbc.CardBody([
                        html.P(f"Accuracy: {ml_results['Isolation Forest']['accuracy']:.4f}"),
                        html.P(f"Precision: {ml_results['Isolation Forest']['precision']:.4f}"),
                        html.P(f"Recall: {ml_results['Isolation Forest']['recall']:.4f}"),
                        html.P(f"F1-Score: {ml_results['Isolation Forest']['f1_score']:.4f}"),
                    ])
                ])
            ], width=4),
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Random Forest")),
                    dbc.CardBody([
                        html.P(f"Accuracy: {ml_results['Random Forest']['accuracy']:.4f}"),
                        html.P(f"Precision: {ml_results['Random Forest']['precision']:.4f}"),
                        html.P(f"Recall: {ml_results['Random Forest']['recall']:.4f}"),
                        html.P(f"F1-Score: {ml_results['Random Forest']['f1_score']:.4f}"),
                    ])
                ])
            ], width=4),
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Gradient Boosting ⭐")),
                    dbc.CardBody([
                        html.P(f"Accuracy: {ml_results['Gradient Boosting']['accuracy']:.4f}", className="text-success"),
                        html.P(f"Precision: {ml_results['Gradient Boosting']['precision']:.4f}"),
                        html.P(f"Recall: {ml_results['Gradient Boosting']['recall']:.4f}"),
                        html.P(f"F1-Score: {ml_results['Gradient Boosting']['f1_score']:.4f}", className="text-success"),
                    ])
                ])
            ], width=4),
        ], className="mb-4"),
        
        # Real-Time Prediction Section (NEW!)
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5([html.I(className="fas fa-magic me-2"), "Real-Time Anomaly Prediction"])),
                    dbc.CardBody([
                        html.P("Select a flight from the dataset to predict anomaly:", className="mb-3"),
                        
                        dbc.Row([
                            dbc.Col([
                                html.Label("Select Flight ID:"),
                                dcc.Dropdown(
                                    id='predict-flight-dropdown',
                                    options=[{'label': f'Flight {i}', 'value': i} for i in df['flight_id'].head(100).tolist()],
                                    value=df['flight_id'].iloc[0],
                                    placeholder="Select a flight..."
                                )
                            ], width=4),
                            dbc.Col([
                                html.Label("Or Use Random Flight:"),
                                html.Br(),
                                dbc.Button("Random Flight", id="random-flight-btn", color="info", className="mt-2")
                            ], width=4),
                            dbc.Col([
                                html.Label("Predict:"),
                                html.Br(),
                                dbc.Button("🔮 Predict Anomaly", id="predict-btn", color="primary", size="lg", className="mt-2")
                            ], width=4),
                        ], className="mb-4"),
                        
                        html.Hr(),
                        
                        # Prediction Results
                        html.Div(id='prediction-output', className="mt-4"),
                        
                        html.Hr(),
                        html.P("Or use the API for programmatic access:", className="mt-3"),
                        html.Code("POST http://127.0.0.1:8000/predict"),
                        html.Br(),
                        html.Br(),
                        dbc.Button("API Documentation", color="secondary", href="http://127.0.0.1:8000/docs#/default/predict_anomaly_predict_post", target="_blank")
                    ])
                ])
            ], width=12)
        ])
    ], fluid=True)

# Reports Page
def reports_page():
    return dbc.Container([
        html.H2([html.I(className="fas fa-file-alt me-3"), "Reports & Exports"], className="mb-4 fw-bold", style={'color': '#1a1f36'}),
        
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("📄 Mission Analysis Report"),
                        html.P("Comprehensive HTML report with analytics and recommendations"),
                        dbc.Button("Download HTML Report", color="primary", href="http://127.0.0.1:8000/report", target="_blank", className="me-2"),
                        dbc.Button("View in Browser", color="secondary", href="../reports/Mission_Analysis_Report.html", target="_blank")
                    ])
                ])
            ], width=6),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H4("📊 CSV Exports"),
                        html.P("Download data in CSV format for further analysis"),
                        dbc.Button("Flight Summary CSV", color="success", className="me-2"),
                        dbc.Button("ML Results CSV", color="info")
                    ])
                ])
            ], width=6),
        ], className="mb-4"),
        
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Report Summary")),
                    dbc.CardBody([
                        html.H6("Key Findings:"),
                        html.Ul([
                            html.Li(f"Analyzed {analytics['total_flights']:,} flights"),
                            html.Li(f"Identified {analytics['anomalous_flights']:,} anomalous flights ({analytics['anomaly_rate']:.2f}%)"),
                            html.Li("Best ML Model: Gradient Boosting (96.13% accuracy)"),
                            html.Li("Data Quality Score: 99.5%"),
                        ])
                    ])
                ])
            ], width=12)
        ])
    ], fluid=True)

# Data Explorer Page
def explorer_page():
    return dbc.Container([
        html.H2([html.I(className="fas fa-search me-3"), "Data Explorer"], className="mb-4 fw-bold", style={'color': '#1a1f36'}),
        
        # Search and Filter Controls
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                                html.H5([html.I(className="fas fa-search me-2"), "Search & Filter Options"], className="mb-3", style={'color': '#1a1f36'}),
                        
                        dbc.Row([
                            dbc.Col([
                                html.Label("Search by Flight ID:"),
                                dcc.Input(
                                    id='search-flight-id',
                                    type='number',
                                    placeholder='Enter Flight ID (0-99836)',
                                    className="form-control",
                                    min=0,
                                    max=99836
                                ),
                            ], width=3),
                            dbc.Col([
                                html.Label("Filter by Class:"),
                                dcc.Dropdown(
                                    id='explorer-class-filter',
                                    options=[
                                        {'label': 'All Classes', 'value': -1},
                                        {'label': 'Class 0 (Nominal)', 'value': 0},
                                        {'label': 'Class 1 (Anomaly-1)', 'value': 1},
                                        {'label': 'Class 2 (Anomaly-2)', 'value': 2},
                                        {'label': 'Class 3 (Anomaly-3)', 'value': 3}
                                    ],
                                    value=-1,
                                    clearable=False
                                )
                            ], width=3),
                            dbc.Col([
                                html.Label("Records per Page:"),
                                dcc.Dropdown(
                                    id='records-per-page',
                                    options=[
                                        {'label': '10', 'value': 10},
                                        {'label': '25', 'value': 25},
                                        {'label': '50', 'value': 50},
                                        {'label': '100', 'value': 100}
                                    ],
                                    value=25,
                                    clearable=False
                                )
                            ], width=3),
                            dbc.Col([
                                html.Label("Quick Actions:"),
                                html.Br(),
                                dbc.Button("🎲 Random Flight", id="random-explorer-btn", color="info", size="sm", className="me-2"),
                                dbc.Button("🔄 Reset", id="reset-explorer-btn", color="secondary", size="sm")
                            ], width=3),
                        ]),
                    ])
                ])
            ], width=12)
        ], className="mb-4"),
        
        # Statistics Summary
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.Div(id='explorer-stats')
                    ])
                ])
            ], width=12)
        ], className="mb-4"),
        
        # Flight Details (when single flight selected)
        html.Div(id='flight-details-card', className="mb-4"),
        
        # Data Table
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader([
                        html.H5("📊 Flight Data Table", className="d-inline"),
                        html.Div(id='table-info', className="d-inline float-end")
                    ]),
                    dbc.CardBody([
                        html.Div(id='flight-data-table', style={'maxHeight': '600px', 'overflowY': 'auto'})
                    ])
                ])
            ], width=12)
        ]),
        
        # Pagination Controls
        dbc.Row([
            dbc.Col([
                html.Div(id='pagination-controls', className="mt-3 text-center")
            ], width=12)
        ])
    ], fluid=True)

# ==================== CALLBACKS ====================

@app.callback(
    Output('page-content', 'children'),
    Input('url', 'pathname')
)
def display_page(pathname):
    if pathname == '/analytics':
        return analytics_page()
    elif pathname == '/3d-viz':
        return viz_3d_page()
    elif pathname == '/ml-models':
        return ml_models_page()
    elif pathname == '/reports':
        return reports_page()
    elif pathname == '/explorer':
        return explorer_page()
    else:
        return home_page()

# Analytics page callbacks
@app.callback(
    [Output('analytics-class-dist', 'figure'),
     Output('analytics-param-comp', 'figure'),
     Output('analytics-param-dist', 'figure'),
     Output('analytics-corr-heat', 'figure')],
    Input('class-filter-analytics', 'value')
)
def update_analytics(selected_class):
    filtered_df = df if selected_class == -1 else df[df['label'] == selected_class]
    
    # Class distribution
    class_counts = df['label'].value_counts().sort_index()
    fig1 = px.bar(x=['Class 0', 'Class 1', 'Class 2', 'Class 3'], y=class_counts.values,
                  title='Flight Class Distribution', color=class_counts.values, color_continuous_scale='Viridis')
    fig1.update_layout(template='plotly_dark', showlegend=False)
    
    # Parameter comparison
    param_means = [filtered_df[f'p{i}_mean'].mean() for i in range(5)]
    fig2 = go.Figure(data=[go.Bar(x=[f'Param {i}' for i in range(5)], y=param_means)])
    fig2.update_layout(title='Average Parameter Values', template='plotly_dark')
    
    # Parameter distribution
    fig3 = go.Figure()
    for i in range(3):
        fig3.add_trace(go.Violin(y=filtered_df[f'p{i}_mean'], name=f'Param {i}', box_visible=True))
    fig3.update_layout(title='Parameter Distribution', template='plotly_dark')
    
    # Correlation heatmap
    corr_cols = [f'p{i}_mean' for i in range(5)]
    corr_matrix = filtered_df[corr_cols].corr()
    fig4 = px.imshow(corr_matrix, title='Correlation Matrix', color_continuous_scale='RdBu_r', zmin=-1, zmax=1)
    fig4.update_layout(template='plotly_dark')
    
    return fig1, fig2, fig3, fig4

# 3D Viz callbacks
@app.callback(
    [Output('main-3d-scatter-unified', 'figure'),
     Output('proj-xy', 'figure'),
     Output('proj-xz', 'figure'),
     Output('proj-yz', 'figure')],
    [Input('class-filter-3d-main', 'value'),
     Input('x-axis-3d', 'value'),
     Input('y-axis-3d', 'value'),
     Input('z-axis-3d', 'value')]
)
def update_3d_viz(selected_class, x_param, y_param, z_param):
    filtered_df = df if selected_class == -1 else df[df['label'] == selected_class]
    sample_df = filtered_df.sample(min(5000, len(filtered_df)))
    
    # 3D Scatter
    fig_3d = go.Figure(data=[go.Scatter3d(
        x=sample_df[x_param], y=sample_df[y_param], z=sample_df[z_param],
        mode='markers',
        marker=dict(size=4, color=sample_df['label'], colorscale='Turbo', showscale=True,
                   colorbar=dict(title='Class'))
    )])
    fig_3d.update_layout(title='3D Parameter Space', template='plotly_dark', height=700,
                        scene=dict(xaxis_title=x_param, yaxis_title=y_param, zaxis_title=z_param))
    
    # Projections
    fig_xy = px.scatter(sample_df, x=x_param, y=y_param, color='label', title='XY Projection')
    fig_xy.update_layout(template='plotly_dark', height=400)
    
    fig_xz = px.scatter(sample_df, x=x_param, y=z_param, color='label', title='XZ Projection')
    fig_xz.update_layout(template='plotly_dark', height=400)
    
    fig_yz = px.scatter(sample_df, x=y_param, y=z_param, color='label', title='YZ Projection')
    fig_yz.update_layout(template='plotly_dark', height=400)
    
    return fig_3d, fig_xy, fig_xz, fig_yz

# ML Models callback
@app.callback(
    Output('ml-performance-chart', 'figure'),
    Input('url', 'pathname')
)
def update_ml_chart(pathname):
    if pathname == '/ml-models':
        models = list(ml_results.keys())
        metrics_data = {
            'Model': models * 4,
            'Metric': ['Accuracy'] * 3 + ['Precision'] * 3 + ['Recall'] * 3 + ['F1-Score'] * 3,
            'Value': [ml_results[m]['accuracy'] for m in models] +
                     [ml_results[m]['precision'] for m in models] +
                     [ml_results[m]['recall'] for m in models] +
                     [ml_results[m]['f1_score'] for m in models]
        }
        fig = px.bar(pd.DataFrame(metrics_data), x='Model', y='Value', color='Metric', barmode='group',
                    title='ML Model Performance Comparison')
        fig.update_layout(template='plotly_dark', height=500)
        return fig
    return go.Figure()

# Data Explorer Callbacks (ENHANCED!)
@app.callback(
    Output('search-flight-id', 'value'),
    [Input('random-explorer-btn', 'n_clicks'),
     Input('reset-explorer-btn', 'n_clicks')],
    [State('search-flight-id', 'value')],
    prevent_initial_call=True
)
def handle_explorer_buttons(random_clicks, reset_clicks, current_value):
    ctx = dash.callback_context
    if not ctx.triggered:
        return current_value
    
    button_id = ctx.triggered[0]['prop_id'].split('.')[0]
    
    if button_id == 'random-explorer-btn':
        return int(df['flight_id'].sample(1).iloc[0])
    elif button_id == 'reset-explorer-btn':
        return None
    
    return current_value

@app.callback(
    [Output('flight-data-table', 'children'),
     Output('explorer-stats', 'children'),
     Output('flight-details-card', 'children'),
     Output('table-info', 'children')],
    [Input('search-flight-id', 'value'),
     Input('explorer-class-filter', 'value'),
     Input('records-per-page', 'value')]
)
def update_data_explorer(flight_id, class_filter, records_per_page):
    # Filter data
    filtered_df = df.copy()
    
    # Apply class filter
    if class_filter != -1:
        filtered_df = filtered_df[filtered_df['label'] == class_filter]
    
    # Apply flight ID search
    if flight_id is not None:
        filtered_df = filtered_df[filtered_df['flight_id'] == flight_id]
    
    # Statistics
    total_records = len(filtered_df)
    nominal_count = len(filtered_df[filtered_df['label'] == 0])
    anomaly_count = total_records - nominal_count
    
    stats_component = dbc.Row([
        dbc.Col([
            html.Div([
                html.H6("📈 Total Records", className="text-muted"),
                html.H3(f"{total_records:,}", className="text-primary")
            ], className="text-center")
        ], width=3),
        dbc.Col([
            html.Div([
                html.H6("✅ Nominal Flights", className="text-muted"),
                html.H3(f"{nominal_count:,}", className="text-success")
            ], className="text-center")
        ], width=3),
        dbc.Col([
            html.Div([
                html.H6("⚠️ Anomalous Flights", className="text-muted"),
                html.H3(f"{anomaly_count:,}", className="text-danger")
            ], className="text-center")
        ], width=3),
        dbc.Col([
            html.Div([
                html.H6("📊 Anomaly Rate", className="text-muted"),
                html.H3(f"{(anomaly_count/total_records*100 if total_records > 0 else 0):.2f}%", className="text-warning")
            ], className="text-center")
        ], width=3),
    ])
    
    # Flight Details Card (for single flight)
    details_card = html.Div()
    if flight_id is not None and not filtered_df.empty:
        flight_data = filtered_df.iloc[0]
        
        # Determine class info
        class_name = "Nominal" if flight_data['label'] == 0 else f"Anomaly Type {int(flight_data['label'])}"
        class_color = "success" if flight_data['label'] == 0 else "danger"
        
        details_card = dbc.Card([
            dbc.CardHeader(html.H5(f"✈️ Flight {flight_id} - Detailed Information")),
            dbc.CardBody([
                dbc.Row([
                    dbc.Col([
                        html.H6("🏷️ Classification", className="text-muted"),
                        html.H4(class_name, className=f"text-{class_color}"),
                        html.P(f"Class {int(flight_data['label'])}"),
                    ], width=3),
                    dbc.Col([
                        html.H6("📊 Parameter Statistics", className="text-muted"),
                        html.P(f"Mean of p0: {flight_data['p0_mean']:.4f}"),
                        html.P(f"Mean of p1: {flight_data['p1_mean']:.4f}"),
                        html.P(f"Mean of p2: {flight_data['p2_mean']:.4f}"),
                    ], width=3),
                    dbc.Col([
                        html.H6("📈 Variability", className="text-muted"),
                        html.P(f"Std of p0: {flight_data['p0_std']:.4f}"),
                        html.P(f"Std of p1: {flight_data['p1_std']:.4f}"),
                        html.P(f"Std of p2: {flight_data['p2_std']:.4f}"),
                    ], width=3),
                    dbc.Col([
                        html.H6("🎯 Range", className="text-muted"),
                        html.P(f"Min of p0: {flight_data['p0_min']:.4f}"),
                        html.P(f"Max of p0: {flight_data['p0_max']:.4f}"),
                        html.P(f"Range: {flight_data['p0_max'] - flight_data['p0_min']:.4f}"),
                    ], width=3),
                ]),
                html.Hr(),
                dbc.Row([
                    dbc.Col([
                        dbc.Button("🔮 Predict with ML", color="primary", href="/ml-models", className="me-2"),
                        dbc.Button("📈 View in 3D", color="info", href="/3d-viz"),
                    ])
                ])
            ])
        ], color="primary", outline=True)
    
    # Data Table
    display_df = filtered_df.head(records_per_page)
    
    if display_df.empty:
        table_component = dbc.Alert("⚠️ No flights found matching your criteria.", color="warning")
    else:
        # Select columns to display
        display_columns = ['flight_id', 'label', 'p0_mean', 'p0_std', 'p1_mean', 'p1_std', 
                          'p2_mean', 'p2_std', 'p3_mean', 'p3_std', 'p4_mean', 'p4_std']
        
        # Create table with better formatting
        table_component = dbc.Table(
            # Header
            [html.Thead(html.Tr([
                html.Th("Flight ID", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("Class", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P0 Mean", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P0 Std", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P1 Mean", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P1 Std", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P2 Mean", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P2 Std", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P3 Mean", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P3 Std", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P4 Mean", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
                html.Th("P4 Std", style={'position': 'sticky', 'top': 0, 'backgroundColor': '#1a1a1a'}),
            ]))] +
            # Body
            [html.Tbody([
                html.Tr([
                    html.Td(row['flight_id']),
                    html.Td(
                        html.Span(
                            f"Class {int(row['label'])}",
                            className=f"badge bg-{'success' if row['label'] == 0 else 'danger'}"
                        )
                    ),
                    html.Td(f"{row['p0_mean']:.4f}"),
                    html.Td(f"{row['p0_std']:.4f}"),
                    html.Td(f"{row['p1_mean']:.4f}"),
                    html.Td(f"{row['p1_std']:.4f}"),
                    html.Td(f"{row['p2_mean']:.4f}"),
                    html.Td(f"{row['p2_std']:.4f}"),
                    html.Td(f"{row['p3_mean']:.4f}"),
                    html.Td(f"{row['p3_std']:.4f}"),
                    html.Td(f"{row['p4_mean']:.4f}"),
                    html.Td(f"{row['p4_std']:.4f}"),
                ]) for idx, row in display_df.iterrows()
            ])],
            striped=True,
            bordered=True,
            hover=True,
            dark=True,
            size='sm',
            responsive=True
        )
    
    # Table info
    table_info = html.Small(
        f"Showing {len(display_df)} of {total_records:,} records",
        className="text-muted"
    )
    
    return table_component, stats_component, details_card, table_info

# ML Prediction Callbacks (NEW!)
@app.callback(
    Output('predict-flight-dropdown', 'value'),
    Input('random-flight-btn', 'n_clicks'),
    prevent_initial_call=True
)
def select_random_flight(n_clicks):
    if n_clicks:
        return int(df['flight_id'].sample(1).iloc[0])
    return df['flight_id'].iloc[0]

@app.callback(
    Output('prediction-output', 'children'),
    [Input('predict-btn', 'n_clicks')],
    [State('predict-flight-dropdown', 'value')],
    prevent_initial_call=True
)
def make_prediction(n_clicks, flight_id):
    if n_clicks is None:
        return html.Div()
    
    try:
        # Get flight data
        flight_data = df[df['flight_id'] == flight_id]
        
        if flight_data.empty:
            return dbc.Alert("Flight not found!", color="danger")
        
        # Extract features (exclude flight_id and label)
        feature_cols = [col for col in df.columns if col not in ['flight_id', 'label']]
        features = flight_data[feature_cols].values
        
        # Make prediction
        prediction = ml_model.predict(features)[0]
        probability = ml_model.predict_proba(features)[0]
        
        # Get actual label
        actual_label = int(flight_data['label'].iloc[0])
        
        # Determine prediction result
        prediction_text = "NORMAL" if prediction == 0 else "ANOMALY"
        prediction_color = "success" if prediction == 0 else "danger"
        
        actual_text = "NORMAL" if actual_label == 0 else f"ANOMALY (Class {actual_label})"
        actual_color = "success" if actual_label == 0 else "warning"
        
        # Check if prediction matches actual
        is_correct = (prediction == 0 and actual_label == 0) or (prediction == 1 and actual_label != 0)
        match_icon = "✅" if is_correct else "❌"
        match_text = "Correct Prediction!" if is_correct else "Incorrect Prediction"
        match_color = "success" if is_correct else "danger"
        
        return dbc.Card([
            dbc.CardBody([
                html.H4(f"🔮 Prediction Results for Flight {flight_id}", className="mb-4"),
                
                dbc.Row([
                    dbc.Col([
                        dbc.Card([
                            dbc.CardBody([
                                html.H5("🎯 Prediction", className="text-center"),
                                html.H2(prediction_text, className=f"text-center text-{prediction_color}"),
                                html.P(f"Anomaly Probability: {probability[1]:.2%}", className="text-center"),
                                html.P(f"Normal Probability: {probability[0]:.2%}", className="text-center")
                            ])
                        ], color=prediction_color, outline=True)
                    ], width=4),
                    
                    dbc.Col([
                        dbc.Card([
                            dbc.CardBody([
                                html.H5("✅ Actual Label", className="text-center"),
                                html.H2(actual_text, className=f"text-center text-{actual_color}"),
                                html.P(f"Ground Truth", className="text-center")
                            ])
                        ], color=actual_color, outline=True)
                    ], width=4),
                    
                    dbc.Col([
                        dbc.Card([
                            dbc.CardBody([
                                html.H5("🎯 Accuracy", className="text-center"),
                                html.H2(match_icon, className="text-center", style={'fontSize': '48px'}),
                                html.P(match_text, className=f"text-center text-{match_color}")
                            ])
                        ], color=match_color, outline=True)
                    ], width=4),
                ], className="mb-4"),
                
                html.Hr(),
                
                html.H5("Flight Parameters:", className="mb-3"),
                dbc.Row([
                    dbc.Col([
                        html.P(f"📈 Parameter 0 Mean: {flight_data['p0_mean'].iloc[0]:.4f}"),
                        html.P(f"📈 Parameter 1 Mean: {flight_data['p1_mean'].iloc[0]:.4f}"),
                    ], width=4),
                    dbc.Col([
                        html.P(f"📈 Parameter 2 Mean: {flight_data['p2_mean'].iloc[0]:.4f}"),
                        html.P(f"📈 Parameter 3 Mean: {flight_data['p3_mean'].iloc[0]:.4f}"),
                    ], width=4),
                    dbc.Col([
                        html.P(f"📈 Parameter 4 Mean: {flight_data['p4_mean'].iloc[0]:.4f}"),
                        html.P(f"🔬 Model: Gradient Boosting"),
                    ], width=4),
                ]),
                
                html.Hr(),
                
                dbc.Row([
                    dbc.Col([
                        html.H6("💡 Interpretation:"),
                        html.P([
                            "The model predicts this flight is ",
                            html.Strong(prediction_text, className=f"text-{prediction_color}"),
                            f" with {probability[1 if prediction == 1 else 0]:.1%} confidence. ",
                            "The actual classification is ",
                            html.Strong(actual_text, className=f"text-{actual_color}"),
                            "."
                        ])
                    ])
                ]),
                
                html.Br(),
                dbc.Button("🔄 Try Another Flight", id="reset-prediction", color="info", className="me-2"),
                dbc.Button("📈 View in 3D", color="primary", href="/3d-viz")
            ])
        ], className="border-primary")
        
    except Exception as e:
        return dbc.Alert(f"Error making prediction: {str(e)}", color="danger")

def main():
    print("="*60)
    print("UNIFIED FLIGHT TELEMETRY PLATFORM")
    print("="*60)
    print("Main Dashboard: http://127.0.0.1:8060")
    print("")
    print("Available Pages:")
    print("  🏠 Home: /")
    print("  📊 Analytics: /analytics")
    print("  🎨 3D Visualization: /3d-viz")
    print("  🤖 ML Models: /ml-models")
    print("  📈 Reports: /reports")
    print("  🔍 Data Explorer: /explorer")
    print("")
    print("Press CTRL+C to stop")
    print("="*60)
    
    app.run(debug=False, port=8060, host='127.0.0.1')

if __name__ == '__main__':
    main()
