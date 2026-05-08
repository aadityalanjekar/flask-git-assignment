from flask import Flask, jsonify, request, render_template
from pymongo import MongoClient
import json

app = Flask(__name__)

# MongoDB connection
client = MongoClient('mongodb://localhost:27017/')
db = client['todoapp']
collection = db['todos']

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api')
def api():
    with open('data.json') as f:
        data = json.load(f)
    return jsonify(data)

@app.route('/submittodoitem', methods=['POST'])
def submit_todo():
    item_name = request.form.get('itemName')
    item_description = request.form.get('itemDescription')
    collection.insert_one({'name': item_name, 'description': item_description})
    return jsonify({'message': 'Item saved successfully!'}), 201

if __name__ == '__main__':
    app.run(debug=True)
