from flask import Flask, request, jsonify
import pickle
import pandas as pd
from flasgger import Swagger, swag_from
import requests

app = Flask(__name__)

# Initialize Swagger
swagger = Swagger(app)

# Load the trained model
model = pickle.load(open('data/model.pkl', 'rb'))

# Load the airports data
airports_df = pd.read_csv('data/airports.csv')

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
@swag_from({
    'responses': {
        '200': {
            'description': 'Prediction result',
            'examples': {
                'application/json': {
                    'delay_probability': 0.75,
                    'confidence': 0.85
                }
            }
        },
        '400': {
            'description': 'Error occurred'
        }
    },
    'parameters': [
        {
            'name': 'day_of_week',
            'in': 'query',
            'type': 'integer',
            'required': True,
            'description': 'Day of the week (0-6)'
        },
        {
            'name': 'airport_id',
            'in': 'query',
            'type': 'integer',
            'required': True,
            'description': 'Airport ID'
        }
    ]
})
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
@swag_from({
    'responses': {
        '200': {
            'description': 'List of airports',
            'examples': {
                'application/json': [
                    {
                        'OriginAirportID': 123,
                        'OriginAirportName': 'Example Airport'
                    }
                ]
            }
        },
        '500': {
            'description': 'Error occurred'
        }
    }
})
def airports():
    """
    Returns a list of airport names and IDs, sorted alphabetically.
    """
    try:
        airports = airports_df[['OriginAirportID', 'OriginAirportName', 'OriginState', 'OriginCity']].drop_duplicates()
        airports = airports.sort_values(by='OriginAirportName')
        airports_list = airports.to_dict(orient='records')

        return jsonify(airports_list)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Add a route to fetch weather data
@app.route('/weather', methods=['GET'])
@swag_from({
    'responses': {
        '200': {
            'description': 'Weather data for airports in the specified state',
            'examples': {
                'application/json': [
                    {
                        'airport': 'Example Airport',
                        'city': 'Example City',
                        'temperature': 25.5,
                        'description': 'clear sky'
                    }
                ]
            }
        },
        '400': {
            'description': 'State parameter is required'
        },
        '404': {
            'description': 'No airports found for the specified state'
        },
        '500': {
            'description': 'Error occurred'
        }
    },
    'parameters': [
        {
            'name': 'state',
            'in': 'query',
            'type': 'string',
            'required': True,
            'description': 'State for which to fetch weather data'
        }
    ]
})
def weather():
    """
    Fetch weather data for airports by state using OpenWeather API.
    Accepts 'state' as a query parameter.
    Returns weather information for airports in the specified state.
    """
    try:
        state = request.args.get('state')
        if not state:
            return jsonify({'error': 'State parameter is required'}), 400

        # Filter airports by state
        state_airports = airports_df[airports_df['OriginState'] == state]
        if state_airports.empty:
            return jsonify({'error': 'No airports found for the specified state'}), 404

        # Fetch weather data for each airport
        weather_data = []
        api_key = 'b68eee8366cc18f9063806d2e3972e26'  # Replace with your OpenWeather API key
        for _, airport in state_airports.iterrows():
            city = airport['OriginCity']
            response = requests.get(
                f'http://api.openweathermap.org/data/2.5/weather',
                params={'q': city, 'appid': api_key, 'units': 'metric'}
            )
            print(response.url)  # Debugging line to check the request URL
            print(response.status_code)  # Debugging line to check the response status code
            print(response.json())  # Debugging line to check the response content
            if response.status_code == 200:
                weather_info = response.json()
                weather_data.append({
                    'airport': airport['OriginAirportName'],
                    'city': city,
                    'temperature': weather_info['main']['temp'],
                    'description': weather_info['weather'][0]['description']
                })
            else:
                weather_data.append({
                    'airport': airport['OriginAirportName'],
                    'city': city,
                    'error': 'Weather data not available'
                })

        return jsonify(weather_data)
    except Exception as e:
        return jsonify({'error': str(e)}), 500

# Remove incorrect reference to swagger_ui_blueprint
# Swagger UI is automatically served by flasgger when initialized.

if __name__ == '__main__':
    app.run(debug=True)