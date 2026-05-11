from flask import Flask, render_template
from flask_socketio import SocketIO
from models import db, Task
import pandas as pd
import numpy as np

app = Flask(__name__)
socketio = SocketIO(app)

app.config['SQLALCHEMY_DATABASE_URI'] = 'postgresql://postgres:AJSQL26###@localhost/taskdb'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

@app.route('/')
def home():
    return render_template('dashboard.html')
   


@app.route('/add-task')
def add_task():

    new_task = Task(
        title="First Task",
        description="My first database task",
        priority="High",
        status="Pending"
    )

    db.session.add(new_task)
    db.session.commit()

    return "Task Added Successfully"


@app.route('/tasks')
def get_tasks():

    tasks = Task.query.all()

    output = ""

    for task in tasks:
        output += f"""
        <h3>{task.title}</h3>
        <p>{task.description}</p>
        <p>{task.priority}</p>
        <p>{task.status}</p>
        <hr>
        """

    return output
@app.route('/delete-task/<int:id>')
def delete_task(id):

    task = Task.query.get(id)

    db.session.delete(task)
    db.session.commit()

    return f"Task {id} Deleted Successfully"
@app.route('/update-task/<int:id>')
def update_task(id):

    task = Task.query.get(id)

    task.status = "Completed"

    db.session.commit()

    return f"Task {id} Updated Successfully"
@app.route('/analytics')
def analytics():

    tasks = Task.query.all()

    data = []

    for task in tasks:
        data.append({
            "title": task.title,
            "status": task.status
        })

    df = pd.DataFrame(data)

    total_tasks = len(df)

    completed_tasks = len(df[df['status'] == 'Completed'])

    pending_tasks = len(df[df['status'] == 'Pending'])

    completion_percentage = np.round(
        (completed_tasks / total_tasks) * 100, 2
    )

    return f"""
    <h2>Total Tasks: {total_tasks}</h2>
    <h2>Completed Tasks: {completed_tasks}</h2>
    <h2>Pending Tasks: {pending_tasks}</h2>
    <h2>Completion Percentage: {completion_percentage}%</h2>
    """


with app.app_context():
    db.create_all()

if __name__ == '__main__':
    socketio.run(app, debug=True)