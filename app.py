from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Global list to store tasks
tasks = []

# Home route to display the todo list
@app.route('/')
def index():
    return render_template('index.html', tasks=enumerate(tasks))
'''
index() Function:
This function is the view function for the home route ('/').
It renders the index.html template using the render_template function provided by Flask.
It passes the tasks list to the template with tasks=enumerate(tasks). The enumerate() function adds index numbers to each task in the list, which can be useful for display purposes.
The template will use this data to display the to-do list.
'''

# Add task route
@app.route('/add', methods=['POST'])
def add_task():
    task = request.form.get('task')
    if task:
        tasks.append(task)
    return redirect(url_for('index'))
'''
add_task() Function:
This function is the view function for the '/add' route.
It handles HTTP POST requests.
It retrieves the task from the form data submitted with the POST request (request.form.get('task')).
If the task is not empty (i.e., if it exists), it adds the task to the tasks list.
After adding the task, it redirects the user back to the home route (index()) using redirect(url_for('index')).
'''

# Remove task route
@app.route('/remove/<int:task_id>')
def remove_task(task_id):
    if task_id < len(tasks):
        del tasks[task_id]
    return redirect(url_for('index'))
'''
remove_task() Function:
This function is the view function for the '/remove/int:task_id' route, where <int:task_id> is a dynamic parameter representing the index of the task to be removed.
It takes task_id as a parameter.
It checks if the task_id is within the range of valid indices in the tasks list.
If the task_id is valid, it deletes the task at that index from the tasks list using del tasks[task_id].
After removing the task, it redirects the user back to the home route (index()).
'''

# Mark task as completed route
@app.route('/complete/<int:task_id>')
def complete_task(task_id):
    if task_id < len(tasks):
        tasks[task_id] = f"[DONE] {tasks[task_id]}"
    return redirect(url_for('index'))
'''
complete_task() Function:
This function is the view function for the '/complete/int:task_id' route, where <int:task_id> is a dynamic parameter representing the index of the task to be marked as completed.
It takes task_id as a parameter.
It checks if the task_id is within the range of valid indices in the tasks list.
If the task_id is valid, it updates the task at that index by prefixing "[DONE] " to the task text.
After marking the task as completed, it redirects the user back to the home route (index()).
'''

if __name__ == '__main__':
    app.run(debug=True)