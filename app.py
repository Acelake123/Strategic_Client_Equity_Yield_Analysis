from flask import Flask, render_template, request, jsonify
import pandas as pd
import pickle
import os

app = Flask(__name__, template_folder='customize_dashboard_deployment')

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, 'model', 'equity_yield_model.pkl')

with open(MODEL_PATH, 'rb') as file:
    model = pickle.load(file)

@app.route('/')
def home():

    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        
        refined_data = {
            'Monthly Premium Auto': data.get('Monthly Premium Auto'),
            'Total Claim Amount': data.get('Total Claim Amount'),
            'Income': data.get('Income'),
            'Number of Policies': data.get('Number of Policies'),
            'Coverage': data.get('Coverage'),
            'Vehicle Class': data.get('Vehicle Class'),
            'Renew Offer Type': data.get('Renew Offer Type'),
            'EmploymentStatus': data.get('EmploymentStatus'),
            'Marital Status': data.get('Marital Status'),
            'Education': data.get('Education')
        }
        
        input_df = pd.DataFrame([refined_data])
        prediction = model.predict(input_df)
        yield_value = float(prediction[0])
        
        return jsonify({'success': True, 'clv': yield_value})
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

if __name__ == '__main__':
    app.run(debug=True, port=5000)