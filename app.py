import os
import joblib
import pandas as pd
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

# Attempt to load the model if it exists
MODEL_PATH = 'model.joblib'
try:
    if os.path.exists(MODEL_PATH):
        model = joblib.load(MODEL_PATH)
        print("Successfully loaded model.joblib.")
    else:
        model = None
        print(f"Warning: {MODEL_PATH} not found. Please train in Colab and place the file here. Using fallback prediction mode.")
except Exception as e:
    model = None
    print(f"Error loading model: {e}")

@app.route('/')
def home():
    # Will render templates/index.html
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    try:
        data = request.json
        print("Received payload:", data)
        
        # In a real scenario we use the pipeline, 
        # But we must format the data as a single row dataframe
        # Features needed: Origin_Port, Destination_Port, Transport_Mode, Product_Category,
        # Distance_km, Weight_MT, Fuel_Price_Index, Geopolitical_Risk_Score, 
        # Weather_Condition, Carrier_Reliability_Score, Lead_Time_Days
        
        # Float conversions
        numeric_fields = ['Distance_km', 'Weight_MT', 'Fuel_Price_Index', 
                          'Geopolitical_Risk_Score', 'Carrier_Reliability_Score', 'Lead_Time_Days']
        
        for field in numeric_fields:
            if field in data:
                data[field] = float(data[field])

        if model is not None:
            df_input = pd.DataFrame([data])
            prediction = model.predict(df_input)[0]
            probability = model.predict_proba(df_input)[0][1]
            
            return jsonify({
                "status": "success",
                "prediction": int(prediction),
                "probability": float(probability),
                "message": "Prediction from trained model."
            })
        else:
            # Fallback logic if model is not yet placed
            # Simple heuristic mock
            risk_score = 0.2
            if data.get('Weather_Condition', '').lower() in ['storm', 'hurricane']:
                risk_score += 0.3
            if data.get('Geopolitical_Risk_Score', 0) > 6:
                risk_score += 0.2
            if data.get('Lead_Time_Days', 0) > 30:
                risk_score += 0.15
            
            risk_score = min(0.99, risk_score)
            mock_prediction = 1 if risk_score > 0.5 else 0
            return jsonify({
                "status": "mock",
                "prediction": mock_prediction,
                "probability": risk_score,
                "message": "Note: Using fallback mock logic. Please run the Colab notebook, download 'model.joblib' and place it in the application folder."
            })
            
    except Exception as e:
        import traceback
        traceback.print_exc()
        return jsonify({"status": "error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
