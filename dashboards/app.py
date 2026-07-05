"""
Phase 5: Interactive Flight Analytics Dashboard
Plotly Dash with real-time analytics visualization
"""

import dash
from dash import dcc, html, Input, Output
import dash_bootstrap_components as dbc
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd
import numpy as np
from pathlib import Path

# Load data
data_path = Path(__file__).parent.parent / "data" / "processed" / "processed_flight_data.parquet"
df = pd.read_parquet(data_path)

# Initialize Dash app
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.CYBORG])

# Calculate KPIs
total_flights = len(df)
nominal = (df['label'] == 0).sum()
anomalous = (df['label'] != 0).sum()
anomaly_rate = (anomalous / total_flights) * 100

# Layout
app.layout = dbc.Container([
    dbc.Row([
        dbc.Col([
            html.H1("🛩️ Aircraft Flight Telemetry Analytics", className="text-center mb-4 mt-4"),
            html.P("NASA DASHlink Flight Data - Real-Time Analytics Platform", className="text-center text-muted")
        ])
    ]),
    
    # KPI Cards
    dbc.Row([
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Total Flights", className="text-center"),
                    html.H2(f"{total_flights:,}", className="text-center text-primary")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Nominal", className="text-center"),
                    html.H2(f"{nominal:,}", className="text-center text-success")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Anomalous", className="text-center"),
                    html.H2(f"{anomalous:,}", className="text-center text-danger")
                ])
            ])
        ], width=3),
        dbc.Col([
            dbc.Card([
                dbc.CardBody([
                    html.H4("Anomaly Rate", className="text-center"),
                    html.H2(f"{anomaly_rate:.2f}%", className="text-center text-warning")
                ])
            ])
        ], width=3),
    ], className="mb-4"),
    
    # Filters
    dbc.Row([
        dbc.Col([
            html.Label("Select Flight Class:"),
            dcc.Dropdown(
                id='class-filter',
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
        ], width=4),
    ], className="mb-4"),
    
    # Charts Row 1
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='class-distribution')
        ], width=6),
        dbc.Col([
            dcc.Graph(id='parameter-comparison')
        ], width=6),
    ], className="mb-4"),
    
    # Charts Row 2
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='parameter-distribution')
        ], width=6),
        dbc.Col([
            dcc.Graph(id='correlation-heatmap')
        ], width=6),
    ], className="mb-4"),
    
    # Charts Row 3
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='anomaly-scatter-2d')
        ], width=6),
        dbc.Col([
            dcc.Graph(id='anomaly-scatter-3d')
        ], width=6),
    ]),
    
], fluid=True)

# Callbacks
@app.callback(
    [Output('class-distribution', 'figure'),
     Output('parameter-comparison', 'figure'),
     Output('parameter-distribution', 'figure'),
     Output('correlation-heatmap', 'figure'),
     Output('anomaly-scatter-2d', 'figure'),
     Output('anomaly-scatter-3d', 'figure')],
    [Input('class-filter', 'value')]
)
def update_charts(selected_class):
    # Filter data
    if selected_class == -1:
        filtered_df = df
    else:
        filtered_df = df[df['label'] == selected_class]
    
    # Chart 1: Class Distribution
    class_counts = df['label'].value_counts().sort_index()
    fig1 = px.bar(
        x=['Class 0\n(Nominal)', 'Class 1\n(Anomaly-1)', 'Class 2\n(Anomaly-2)', 'Class 3\n(Anomaly-3)'],
        y=class_counts.values,
        title='Flight Class Distribution',
        labels={'x': 'Class', 'y': 'Count'},
        color=class_counts.values,
        color_continuous_scale='Viridis'
    )
    fig1.update_layout(template='plotly_dark', showlegend=False)
    
    # Chart 2: Parameter Comparison
    param_means = [filtered_df[f'p{i}_mean'].mean() for i in range(5)]
    fig2 = go.Figure(data=[
        go.Bar(x=[f'Param {i}' for i in range(5)], y=param_means, marker_color='lightblue')
    ])
    fig2.update_layout(title='Average Parameter Values', template='plotly_dark')
    
    # Chart 3: Parameter Distribution
    fig3 = go.Figure()
    for i in range(3):
        fig3.add_trace(go.Violin(
            y=filtered_df[f'p{i}_mean'],
            name=f'Param {i}',
            box_visible=True,
            meanline_visible=True
        ))
    fig3.update_layout(title='Parameter Distribution', template='plotly_dark')
    
    # Chart 4: Correlation Heatmap
    corr_cols = [f'p{i}_mean' for i in range(5)]
    corr_matrix = filtered_df[corr_cols].corr()
    fig4 = px.imshow(
        corr_matrix,
        labels=dict(color="Correlation"),
        x=[f'P{i}' for i in range(5)],
        y=[f'P{i}' for i in range(5)],
        title='Parameter Correlation Matrix',
        color_continuous_scale='RdBu_r',
        zmin=-1, zmax=1
    )
    fig4.update_layout(template='plotly_dark')
    
    # Chart 5: 2D Anomaly Scatter
    sample_df = filtered_df.sample(min(5000, len(filtered_df)))
    fig5 = px.scatter(
        sample_df,
        x='p0_mean',
        y='p1_mean',
        color='label',
        title='Flight Parameter Space (2D Projection)',
        labels={'p0_mean': 'Parameter 0', 'p1_mean': 'Parameter 1'},
        color_continuous_scale='Turbo'
    )
    fig5.update_layout(template='plotly_dark')
    
    # Chart 6: 3D Anomaly Scatter (NEW!)
    sample_df_3d = filtered_df.sample(min(3000, len(filtered_df)))
    fig6 = go.Figure(data=[go.Scatter3d(
        x=sample_df_3d['p0_mean'],
        y=sample_df_3d['p1_mean'],
        z=sample_df_3d['p2_mean'],
        mode='markers',
        marker=dict(
            size=3,
            color=sample_df_3d['label'],
            colorscale='Turbo',
            showscale=True,
            colorbar=dict(title='Flight Class'),
            line=dict(width=0.5, color='white')
        ),
        text=[f'Flight {fid}<br>Class {label}' 
              for fid, label in zip(sample_df_3d['flight_id'], sample_df_3d['label'])],
        hovertemplate='<b>%{text}</b><br>' +
                      'P0: %{x:.2f}<br>' +
                      'P1: %{y:.2f}<br>' +
                      'P2: %{z:.2f}<br>' +
                      '<extra></extra>'
    )])
    
    fig6.update_layout(
        title='Flight Parameter Space (3D Projection)',
        template='plotly_dark',
        scene=dict(
            xaxis=dict(title='Parameter 0', backgroundcolor='rgb(20, 24, 54)', gridcolor='gray'),
            yaxis=dict(title='Parameter 1', backgroundcolor='rgb(20, 24, 54)', gridcolor='gray'),
            zaxis=dict(title='Parameter 2', backgroundcolor='rgb(20, 24, 54)', gridcolor='gray'),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.3)
            )
        ),
        height=600,
        margin=dict(l=0, r=0, b=0, t=40)
    )
    
    return fig1, fig2, fig3, fig4, fig5, fig6

def main():
    print("="*60)
    print("STARTING DASHBOARD SERVER")
    print("="*60)
    print("Dashboard URL: http://127.0.0.1:8050")
    print("Press CTRL+C to stop the server")
    print("="*60)
    
    app.run(debug=False, port=8050, host='127.0.0.1')

if __name__ == '__main__':
    main()
