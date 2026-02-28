from flask import Flask, render_template, request
import helper
import pickle
import numpy as np

app = Flask(__name__)
model = pickle.load(open('model.pkl', 'rb'))


@app.route('/')
def home():
    return render_template('index.html', result=None, q1='', q2='')


@app.route('/predict', methods=['POST'])
def predict():
    q1 = request.form.get('q1', '')
    q2 = request.form.get('q2', '')

    query = helper.query_point_creator(q1, q2)
    result = model.predict(query)[0]

    return render_template('index.html', result=int(result), q1=q1, q2=q2)


if __name__ == '__main__':
    app.run(debug=True)