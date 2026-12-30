
from flask import Flask, request, render_template_string
import pandas as pd
import joblib
import numpy as np

app = Flask(__name__)

# Load trained model and dataset
model = joblib.load('/content/student_performance_model.pkl')
data = pd.read_csv('/content/student_data_processed.csv')

# Get model input features in original order
features = [col for col in data.columns if col != 'G3']

HTML = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Performance Prediction</title>
    <style>
        body {
            font-family: Arial;
            background: #eef2f7;
            padding: 30px;
        }
        .container {
            background: white;
            max-width: 650px;
            margin: auto;
            padding: 25px;
            border-radius: 12px;
        }
        input {
            width: 95%;
            padding: 10px;
            margin: 7px 0 15px;
        }
        button {
            background: #17365d;
            color: white;
            padding: 12px 25px;
            border: none;
            cursor: pointer;
        }
        .result { color: green; font-weight: bold; }
        .error { color: red; }
    </style>
</head>
<body>
<div class="container">
    <h2>Student Performance Prediction</h2>
    <p>Enter student information to predict the final grade.</p>

    <form method="POST">
        {% for feature in features %}
            <label>{{ feature }}</label>
            <input type="number" step="any" name="{{ feature }}"
            value="{{ defaults[feature] }}" required>
        {% endfor %}
        <button type="submit">Predict</button>
    </form>

    {% if prediction is not none %}
        <h3 class="result">Predicted G3 Grade: {{ prediction }}</h3>
    {% endif %}

    {% if error %}
        <p class="error">{{ error }}</p>
    {% endif %}
</div>
</body>
</html>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    prediction = None
    error = None
    defaults = data.iloc[0][features].to_dict()

    if request.method == 'POST':
        try:
            values = [float(request.form[f]) for f in features]

            if not np.isfinite(values).all():
                raise ValueError("Please enter valid numeric values.")

            input_data = pd.DataFrame([values], columns=features)
            prediction = round(float(model.predict(input_data)[0]), 2)

        except (ValueError, TypeError):
            error = "Invalid input. Please enter valid numeric values."

    return render_template_string(
        HTML, features=features,
        defaults=defaults,
        prediction=prediction,
        error=error
    )

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
