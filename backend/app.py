from flask import Flask, jsonify, request
from flask_cors import CORS
from models import db, Task  
import os

app = Flask(__name__)
CORS(app)

app.config['SQLALCHEMY_DATABASE_URI'] = os.getenv('DATABASE_URL')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app) 

@app.route('/api/tasks', methods=['GET'])
def get_tasks():
    tasks = Task.query.all()
    return jsonify([task.to_dict() for task in tasks])

@app.route('/api/tasks', methods=['POST'])
def add_task():
    data = request.get_json()
    
    if not data or 'title' not in data:
        return jsonify({'error': 'Title required'}), 400
    
    task = Task(title=data['title'])
    db.session.add(task)
    db.session.commit()
    
    return jsonify(task.to_dict()), 201

@app.route('/api/tasks/<int:id>/', methods=['PUT'])
def toggle_task(id):
    task = Task.query.get_or_404(id)
    task.done = not task.done
    db.session.commit()
    return jsonify(task.to_dict())

@app.route('/api/tasks/<int:id>', methods=['DELETE'])
def delete_task(id):
    task = Task.query.get_or_404(id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({'success': True})

@app.route('/api/tasks/', methods=['DELETE'])
def delete_tasks():
    tasks = Task.query.all()
    for task in tasks:
        db.session.delete(task)
    db.session.commit()
    return jsonify({'success' : True,'message': 'All tasks deleted'})

# App starten
if __name__ == '__main__':
    with app.app_context():
        db.create_all()  # Erstellt alle Tabellen aus models.py
    app.run(host='0.0.0.0', port=5000, debug=True)
