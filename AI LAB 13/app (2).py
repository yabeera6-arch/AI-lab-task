
from flask import Flask, request, render_template_string
import joblib
import pandas as pd

app = Flask(__name__)

model = joblib.load('/content/titanic_best_model.pkl')

HTML = """
<h2>Titanic Survival Prediction</h2>
<form method="POST">
    Pclass: <input name="Pclass" type="number" min="1" max="3" required><br><br>
    Sex:
    <select name="Sex" required>
        <option value="male">Male</option>
        <option value="female">Female</option>
    </select><br><br>
    Age: <input name="Age" type="number" min="0" max="100" step="any" required><br><br>
    SibSp: <input name="SibSp" type="number" min="0" required><br><br>
    Parch: <input name="Parch" type="number" min="0" required><br><br>
    Fare: <input name="Fare" type="number" min="0" step="any" required><br><br>
    Embarked:
    <select name="Embarked" required>
        <option value="S">S</option>
        <option value="C">C</option>
        <option value="Q">Q</option>
    </select><br><br>
    <button type="submit">Predict</button>
</form>

<h3>{{ result }}</h3>
"""

@app.route('/', methods=['GET', 'POST'])
def home():
    result = ""

    if request.method == 'POST':
        try:
            data = {
                'Pclass': int(request.form['Pclass']),
                'Sex': request.form['Sex'],
                'Age': float(request.form['Age']),
                'SibSp': int(request.form['SibSp']),
                'Parch': int(request.form['Parch']),
                'Fare': float(request.form['Fare']),
                'Embarked': request.form['Embarked']
            }

            if data['Pclass'] not in [1, 2, 3]:
                raise ValueError("Invalid passenger class.")

            if data['Sex'] not in ['male', 'female']:
                raise ValueError("Invalid sex value.")

            if data['Embarked'] not in ['C', 'Q', 'S']:
                raise ValueError("Invalid embarkation value.")

            if data['Age'] < 0 or data['Fare'] < 0:
                raise ValueError("Age and Fare cannot be negative.")

            if data['SibSp'] < 0 or data['Parch'] < 0:
                raise ValueError("Family counts cannot be negative.")

            passenger = pd.DataFrame([data])
            prediction = model.predict(passenger)[0]

            result = (
                "Prediction: Survived"
                if prediction == 1
                else "Prediction: Did Not Survive"
            )

        except (ValueError, KeyError):
            result = "Invalid or missing input. Please enter valid values."

    return render_template_string(HTML, result=result)

if __name__ == '__main__':
    app.run()
