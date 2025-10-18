from flask import Flask, request, jsonify, render_template
from flask_cors import CORS
import pandas as pd
import numpy as np
import joblib
import os

# Preprocessing features & labels
corr_features = ['PM2.5', 'PM10', 'SO2', 'NOx', 'NO2']
other_features = ['VOCs', 'CO']
cluster_label_map = {0: 'Good Air Quality', 1: 'Poor Air Quality'}

# Load CSV for outlier clipping
df = pd.read_csv("data/air_quality_dataset.csv")

# Flask API
app = Flask(__name__)
CORS(app)

# Load saved preprocessing objects and model using relative path
base_dir = os.path.dirname(__file__)
scaler = joblib.load(os.path.join(base_dir, 'models', 'corr_scaler.joblib'))
sc = joblib.load(os.path.join(base_dir, 'models', 'scaler.joblib'))
pca = joblib.load(os.path.join(base_dir, 'models', 'pca.joblib'))
kmeans = joblib.load(os.path.join(base_dir, 'models', 'kmeans_model.joblib'))

# Serve main HTML page
@app.route('/')
def home():
    return render_template('banner.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/blog')
def blog():
    return render_template('blog.html')

@app.route('/contact')
def contact():
    return render_template('contact.html')

# Health check endpoint
@app.route('/health', methods=['GET'])
def health():
    return jsonify({"message": "Flask is running"})

# Prediction endpoint
@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        input_df = pd.DataFrame([{
            'PM2.5': data.get('pm25'),
            'PM10': data.get('pm10'),
            'NOx': data.get('nox'),
            'NO2': data.get('no2'),
            'SO2': data.get('so2'),
            'VOCs': data.get('voc'),
            'CO': data.get('co')
        }])

        # Outlier handling using original dataset quantiles
        for col in input_df.columns:
            lower_limit = df[col].quantile(0.05)
            upper_limit = df[col].quantile(0.95)
            input_df[col] = np.clip(input_df[col], lower_limit, upper_limit)

        # Apply preprocessing and model
        corr_input = input_df[corr_features]
        other_input = input_df[other_features]

        corr_scaled = scaler.transform(corr_input)
        pca_input = pca.transform(corr_scaled)
        pca_df = pd.DataFrame(pca_input, columns=['Pollution_PC1'])

        final_input = pd.concat([pca_df, other_input.reset_index(drop=True)], axis=1)
        final_scaled = sc.transform(final_input)

        cluster = kmeans.predict(final_scaled)[0]
        result = cluster_label_map.get(cluster, "Unknown")

        return jsonify({
            'cluster': int(cluster),
            'result': result,
            'note': 'Input processed with outlier handling (5th–95th percentile clipping).'
        })

    except Exception as e:
        print("Error in prediction:", e)
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)
