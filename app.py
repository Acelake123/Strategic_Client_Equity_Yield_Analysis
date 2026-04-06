from flask import Flask, render_template, request, jsonify
import pandas as pd
import pickle
import os
import traceback 

app = Flask(__name__, template_folder='flask_dashboard_deployment')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'model', 'equity_yield_model.pkl')

try:
    with open(MODEL_PATH, 'rb') as file:
        model = pickle.load(file)
        print("Model loaded successfully!")
except Exception as e:
    print(f"Error loading model: {e}")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        refined_data = {
            'Monthly Premium Auto': float(data.get('Monthly Premium Auto', 0)),
            'Total Claim Amount': float(data.get('Total Claim Amount', 0)),
            'Income': float(data.get('Income', 0)),
            'Number of Policies': float(data.get('Number of Policies', 0)),
            'Coverage': data.get('Coverage', ''),
            'Vehicle Class': data.get('Vehicle Class', ''),
            'Renew Offer Type': data.get('Renew Offer Type', ''),
            'EmploymentStatus': data.get('EmploymentStatus', ''),
            'Marital Status': data.get('Marital Status', ''),
            'Education': data.get('Education', '')
        }
        
        input_df = pd.DataFrame([refined_data])
        
        prediction = model.predict(input_df)
        yield_value = float(prediction[0])
        
        return jsonify({'success': True, 'clv': yield_value})
        
    except Exception as e:
        print("--- ERROR DURING PREDICTION ---")
        traceback.print_exc()
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', debug=True, port=5000)