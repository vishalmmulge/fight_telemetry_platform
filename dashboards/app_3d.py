"""
Enhanced 3D Flight Visualization Dashboard
Interactive 3D parameter space with advanced controls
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

# Initialize app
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
            html.H1("🛩️ 3D Flight Telemetry Visualization", className="text-center mb-4 mt-4"),
            html.P("Interactive 3D Parameter Space Analysis", className="text-center text-muted")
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
    
    # Controls Row
    dbc.Row([
        dbc.Col([
            html.Label("Flight Class Filter:"),
            dcc.Dropdown(
                id='class-filter-3d',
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
            html.Label("X-Axis Parameter:"),
            dcc.Dropdown(
                id='x-axis-param',
                options=[{'label': f'Parameter {i}', 'value': f'p{i}_mean'} for i in range(5)],
                value='p0_mean',
                clearable=False
            )
        ], width=3),
        dbc.Col([
            html.Label("Y-Axis Parameter:"),
            dcc.Dropdown(
                id='y-axis-param',
                options=[{'label': f'Parameter {i}', 'value': f'p{i}_mean'} for i in range(5)],
                value='p1_mean',
                clearable=False
            )
        ], width=3),
        dbc.Col([
            html.Label("Z-Axis Parameter:"),
            dcc.Dropdown(
                id='z-axis-param',
                options=[{'label': f'Parameter {i}', 'value': f'p{i}_mean'} for i in range(5)],
                value='p2_mean',
                clearable=False
            )
        ], width=3),
    ], className="mb-4"),
    
    # 3D Visualization Row
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='main-3d-scatter', style={'height': '700px'})
        ], width=12),
    ], className="mb-4"),
    
    # Additional Charts
    dbc.Row([
        dbc.Col([
            dcc.Graph(id='projection-xy')
        ], width=4),
        dbc.Col([
            dcc.Graph(id='projection-xz')
        ], width=4),
        dbc.Col([
            dcc.Graph(id='projection-yz')
        ], width=4),
    ]),
    
], fluid=True)

@app.callback(
    [Output('main-3d-scatter', 'figure'),
     Output('projection-xy', 'figure'),
     Output('projection-xz', 'figure'),
     Output('projection-yz', 'figure')],
    [Input('class-filter-3d', 'value'),
     Input('x-axis-param', 'value'),
     Input('y-axis-param', 'value'),
     Input('z-axis-param', 'value')]
)
def update_3d_visualization(selected_class, x_param, y_param, z_param):
    # Filter data
    if selected_class == -1:
        filtered_df = df
    else:
        filtered_df = df[df['label'] == selected_class]
    
    # Sample for performance
    sample_size = min(5000, len(filtered_df))
    sample_df = filtered_df.sample(sample_size)
    
    # Main 3D Scatter Plot
    fig_3d = go.Figure(data=[go.Scatter3d(
        x=sample_df[x_param],
        y=sample_df[y_param],
        z=sample_df[z_param],
        mode='markers',
        marker=dict(
            size=4,
            color=sample_df['label'],
            colorscale=[
                [0, '#00ff00'],      # Green for nominal
                [0.33, '#ffff00'],   # Yellow for anomaly 1
                [0.67, '#ff8800'],   # Orange for anomaly 2
                [1, '#ff0000']       # Red for anomaly 3
            ],
            showscale=True,
            colorbar=dict(
                title='Flight<br>Class',
                tickvals=[0, 1, 2, 3],
                ticktext=['Nominal', 'Anomaly-1', 'Anomaly-2', 'Anomaly-3']
            ),
            line=dict(width=0.5, color='rgba(255,255,255,0.3)')
        ),
        text=[f'Flight {fid}<br>Class {label}' 
              for fid, label in zip(sample_df['flight_id'], sample_df['label'])],
        hovertemplate='<b>%{text}</b><br>' +
                      x_param.replace('_mean', '').upper() + ': %{x:.3f}<br>' +
                      y_param.replace('_mean', '').upper() + ': %{y:.3f}<br>' +
                      z_param.replace('_mean', '').upper() + ': %{z:.3f}<br>' +
                      '<extra></extra>'
    )])
    
    fig_3d.update_layout(
        title={
            'text': f'3D Flight Parameter Space<br><sub>{sample_size:,} flights sampled</sub>',
            'x': 0.5,
            'xanchor': 'center'
        },
        template='plotly_dark',
        scene=dict(
            xaxis=dict(
                title=x_param.replace('_mean', '').upper(),
                backgroundcolor='rgb(20, 24, 54)',
                gridcolor='rgba(128,128,128,0.3)'
            ),
            yaxis=dict(
                title=y_param.replace('_mean', '').upper(),
                backgroundcolor='rgb(20, 24, 54)',
                gridcolor='rgba(128,128,128,0.3)'
            ),
            zaxis=dict(
                title=z_param.replace('_mean', '').upper(),
                backgroundcolor='rgb(20, 24, 54)',
                gridcolor='rgba(128,128,128,0.3)'
            ),
            camera=dict(
                eye=dict(x=1.5, y=1.5, z=1.3)
            )
        ),
        height=700,
        margin=dict(l=0, r=0, b=0, t=60)
    )
    
    # XY Projection
    fig_xy = px.scatter(
        sample_df,
        x=x_param,
        y=y_param,
        color='label',
        title=f'XY Projection',
        labels={x_param: x_param.replace('_mean', '').upper(), 
                y_param: y_param.replace('_mean', '').upper()},
        color_continuous_scale='Turbo'
    )
    fig_xy.update_layout(template='plotly_dark', height=400)
    
    # XZ Projection
    fig_xz = px.scatter(
        sample_df,
        x=x_param,
        y=z_param,
        color='label',
        title=f'XZ Projection',
        labels={x_param: x_param.replace('_mean', '').upper(), 
                z_param: z_param.replace('_mean', '').upper()},
        color_continuous_scale='Turbo'
    )
    fig_xz.update_layout(template='plotly_dark', height=400)
    
    # YZ Projection
    fig_yz = px.scatter(
        sample_df,
        x=y_param,
        y=z_param,
        color='label',
        title=f'YZ Projection',
        labels={y_param: y_param.replace('_mean', '').upper(), 
                z_param: z_param.replace('_mean', '').upper()},
        color_continuous_scale='Turbo'
    )
    fig_yz.update_layout(template='plotly_dark', height=400)
    
    return fig_3d, fig_xy, fig_xz, fig_yz

def main():
    print("="*60)
    print("STARTING 3D VISUALIZATION DASHBOARD")
    print("="*60)
    print("Dashboard URL: http://127.0.0.1:8051")
    print("Press CTRL+C to stop the server")
    print("="*60)
    
    app.run(debug=False, port=8051, host='127.0.0.1')

if __name__ == '__main__':
    main()
