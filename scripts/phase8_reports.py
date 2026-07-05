"""
Phase 8: Automated Mission Report Generation
Generate HTML and CSV reports
"""

import pandas as pd
import json
from datetime import datetime
from pathlib import Path

class MissionReportGenerator:
    def __init__(self, data_path, metrics_path, ml_results_path):
        self.df = pd.read_parquet(data_path)
        
        with open(metrics_path) as f:
            self.metrics = json.load(f)
        
        with open(ml_results_path) as f:
            self.ml_results = json.load(f)
        
    def generate_html_report(self, output_path):
        """Generate comprehensive HTML report"""
        print("Generating HTML report...")
        
        html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Aircraft Flight Telemetry Analytics Report</title>
    <style>
        body {{
            font-family: Arial, sans-serif;
            margin: 40px;
            background-color: #f5f5f5;
        }}
        .container {{
            background-color: white;
            padding: 30px;
            border-radius: 10px;
            box-shadow: 0 0 10px rgba(0,0,0,0.1);
        }}
        h1 {{
            color: #1f77b4;
            text-align: center;
            border-bottom: 3px solid #1f77b4;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #2c3e50;
            margin-top: 30px;
            border-left: 5px solid #1f77b4;
            padding-left: 15px;
        }}
        table {{
            width: 100%;
            border-collapse: collapse;
            margin: 20px 0;
        }}
        th, td {{
            padding: 12px;
            text-align: left;
            border: 1px solid #ddd;
        }}
        th {{
            background-color: #1f77b4;
            color: white;
        }}
        tr:nth-child(even) {{
            background-color: #f2f2f2;
        }}
        .metric-card {{
            display: inline-block;
            width: 23%;
            margin: 1%;
            padding: 15px;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            border-radius: 8px;
            text-align: center;
        }}
        .metric-value {{
            font-size: 32px;
            font-weight: bold;
            margin: 10px 0;
        }}
        .metric-label {{
            font-size: 14px;
            opacity: 0.9;
        }}
        .summary {{
            background-color: #e8f4f8;
            padding: 20px;
            border-radius: 8px;
            margin: 20px 0;
        }}
        .recommendations {{
            background-color: #fff9e6;
            padding: 20px;
            border-radius: 8px;
            margin: 20px 0;
        }}
        .recommendations li {{
            margin: 10px 0;
        }}
        .footer {{
            text-align: center;
            margin-top: 40px;
            padding-top: 20px;
            border-top: 2px solid #ddd;
            color: #666;
        }}
    </style>
</head>
<body>
    <div class="container">
        <h1>Aircraft Flight Telemetry Analytics Platform</h1>
        <p style="text-align: center; color: #666;">
            Mission Analysis Report | Generated: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
        </p>
        
        <div style="margin: 30px 0;">
            <div class="metric-card">
                <div class="metric-label">Total Flights</div>
                <div class="metric-value">{self.metrics['total_flights']:,}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Nominal</div>
                <div class="metric-value">{self.metrics['nominal_flights']:,}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Anomalous</div>
                <div class="metric-value">{self.metrics['anomalous_flights']:,}</div>
            </div>
            <div class="metric-card">
                <div class="metric-label">Anomaly Rate</div>
                <div class="metric-value">{self.metrics['anomaly_rate']:.2f}%</div>
            </div>
        </div>
        
        <h2>Executive Summary</h2>
        <div class="summary">
            <p>
                This report presents a comprehensive analysis of <strong>{self.metrics['total_flights']:,}</strong> aircraft flights 
                from the NASA DASHlink Flight Data dataset. The analysis identified <strong>{self.metrics['anomalous_flights']:,}</strong> 
                anomalous flights (<strong>{self.metrics['anomaly_rate']:.2f}%</strong> anomaly rate) using advanced machine learning 
                techniques.
            </p>
            <p>
                Three ML models were trained with <strong>Gradient Boosting</strong> achieving the best performance 
                with an F1-Score of <strong>{self.ml_results['Gradient Boosting']['f1_score']:.4f}</strong> and 
                accuracy of <strong>{self.ml_results['Gradient Boosting']['accuracy']:.4f}</strong>.
            </p>
        </div>
        
        <h2>Mission Statistics</h2>
        <table>
            <tr>
                <th>Metric</th>
                <th>Value</th>
            </tr>
            <tr>
                <td>Total Flights Analyzed</td>
                <td>{self.metrics['total_flights']:,}</td>
            </tr>
            <tr>
                <td>Nominal Flights (Class 0)</td>
                <td>{self.metrics['nominal_flights']:,} ({self.metrics['class_0_percentage']}%)</td>
            </tr>
            <tr>
                <td>Anomaly Type 1 (Class 1)</td>
                <td>{self.metrics['class_1_count']:,} ({self.metrics['class_1_percentage']}%)</td>
            </tr>
            <tr>
                <td>Anomaly Type 2 (Class 2)</td>
                <td>{self.metrics['class_2_count']:,} ({self.metrics['class_2_percentage']}%)</td>
            </tr>
            <tr>
                <td>Anomaly Type 3 (Class 3)</td>
                <td>{self.metrics['class_3_count']:,} ({self.metrics['class_3_percentage']}%)</td>
            </tr>
            <tr>
                <td>Overall Anomaly Rate</td>
                <td>{self.metrics['anomaly_rate']}%</td>
            </tr>
        </table>
        
        <h2>Machine Learning Model Performance</h2>
        <table>
            <tr>
                <th>Model</th>
                <th>Accuracy</th>
                <th>Precision</th>
                <th>Recall</th>
                <th>F1-Score</th>
            </tr>
"""
        
        for model_name, results in self.ml_results.items():
            html_content += f"""
            <tr>
                <td>{model_name}</td>
                <td>{results['accuracy']:.4f}</td>
                <td>{results['precision']:.4f}</td>
                <td>{results['recall']:.4f}</td>
                <td>{results['f1_score']:.4f}</td>
            </tr>
"""
        
        html_content += """
        </table>
        
        <h2>Recommendations</h2>
        <div class="recommendations">
            <ol>
                <li><strong>Anomaly Monitoring:</strong> Continue monitoring Class 1-3 anomalies for pattern recognition and trend analysis.</li>
                <li><strong>Real-Time Detection:</strong> Implement real-time anomaly detection using the trained Gradient Boosting model in production.</li>
                <li><strong>Data Expansion:</strong> Expand telemetry parameter collection for improved prediction accuracy and coverage.</li>
                <li><strong>Deep-Dive Analysis:</strong> Conduct comprehensive analysis on high-risk flights (Class 2 and 3) to identify root causes.</li>
                <li><strong>Model Maintenance:</strong> Schedule regular model retraining with new flight data to maintain accuracy.</li>
                <li><strong>Predictive Maintenance:</strong> Integrate findings with aircraft maintenance schedules for proactive interventions.</li>
            </ol>
        </div>
        
        <div class="footer">
            <p><strong>Aircraft Flight Telemetry Analytics Platform</strong></p>
            <p>Powered by NASA DASHlink Flight Data</p>
            <p>Data-driven insights for safer aviation</p>
        </div>
    </div>
</body>
</html>
"""
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(html_content)
        
        print(f"[OK] HTML report saved: {Path(output_path).name}")
        
    def export_csv_summary(self, output_path):
        """Export summary statistics as CSV"""
        summary_df = pd.DataFrame({
            'Metric': [
                'Total Flights',
                'Nominal Flights',
                'Anomalous Flights',
                'Anomaly Rate',
                'Class 0 Count',
                'Class 1 Count',
                'Class 2 Count',
                'Class 3 Count'
            ],
            'Value': [
                self.metrics['total_flights'],
                self.metrics['nominal_flights'],
                self.metrics['anomalous_flights'],
                f"{self.metrics['anomaly_rate']}%",
                self.metrics['class_0_count'],
                self.metrics['class_1_count'],
                self.metrics['class_2_count'],
                self.metrics['class_3_count']
            ]
        })
        
        summary_df.to_csv(output_path, index=False)
        print(f"[OK] CSV exported: {Path(output_path).name}")
    
    def export_ml_results(self, output_path):
        """Export ML model results as CSV"""
        ml_df = pd.DataFrame(self.ml_results).T
        ml_df.to_csv(output_path)
        print(f"[OK] ML results exported: {Path(output_path).name}")

def main():
    data_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\data\processed\processed_flight_data.parquet"
    metrics_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\reports\analytics_metrics.json"
    ml_results_path = r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\models\model_results.json"
    
    output_dir = Path(r"C:\Users\visha\Desktop\LIFE\flight_telemetry_platform\reports")
    output_dir.mkdir(parents=True, exist_ok=True)
    
    print("="*60)
    print("MISSION REPORT GENERATOR")
    print("="*60)
    
    generator = MissionReportGenerator(data_path, metrics_path, ml_results_path)
    
    html_path = output_dir / "Mission_Analysis_Report.html"
    generator.generate_html_report(str(html_path))
    
    csv_path = output_dir / "Flight_Summary.csv"
    generator.export_csv_summary(str(csv_path))
    
    ml_csv_path = output_dir / "ML_Model_Results.csv"
    generator.export_ml_results(str(ml_csv_path))
    
    print("\n" + "="*60)
    print("REPORTS GENERATED")
    print("="*60)
    print(f"HTML: {html_path.name}")
    print(f"CSV Summary: {csv_path.name}")
    print(f"ML Results: {ml_csv_path.name}")
    print("="*60)
    
    print("\n[SUCCESS] Report generation complete!")

if __name__ == "__main__":
    main()
