from flask import Flask, request, jsonify
import pickle
import pandas as pd

app = Flask(__name__)

# Load the trained model
model = pickle.load(open('possible-solution/server/model.pkl', 'rb'))

# Load the airports data
airports_df = pd.read_csv('possible-solution/server/airports.csv')

# Enable CORS
@app.after_request
def after_request(response):
    """
    Enable CORS
    """
    response.headers.add('Access-Control-Allow-Origin', '*')
    response.headers.add('Access-Control-Allow-Headers', 'Content-Type,Authorization')
    return response

@app.route('/predict', methods=['GET'])
def predict():
    """
    Predict the likelihood of a flight delay.
    Accepts 'day_of_week' and 'airport_id' as query parameters.
    Returns the delay probability and confidence percentage.
    """
    try:
        day_of_week = int(request.args.get('day_of_week'))
        airport_id = int(request.args.get('airport_id'))

        # Make prediction
        prediction = model.predict_proba([[day_of_week, airport_id]])[0]
        delay_probability = prediction[1]  # Probability of delay
        confidence = max(prediction)  # Confidence of the prediction

        return jsonify({
            'delay_probability': delay_probability,
            'confidence': confidence
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

@app.route('/airports', methods=['GET'])
def airports():
    """
    Returns a list of airport names and IDs, sorted alphabetically.
    """
    try:
        airports = airports_df[['OriginAirportID', 'OriginAirportName']].drop_duplicates()
        airports = airports.sort_values(by='OriginAirportName')
        airports_list = airports.to_dict(orient='records')

        return jsonify(airports_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)