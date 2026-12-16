from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

tasks = []

PAGE = """
<h1>To-Do List</h1>
<form method="post" action="/add">
    <input name="task">
    <button>Add</button>
</form>
"""

@app.route("/")
def home():
    html = PAGE
    for i in range(len(tasks)):
        link = f"/delete/{i}"
        html += f"<p>{tasks[i]} "
        html += f'<a href="{link}">X</a></p>'
    return html

@app.route("/add", methods=["POST"])
def add():
    new_task = request.form["task"]
    if new_task != "":
        tasks.append(escape(new_task))
    return redirect("/")

@app.route("/delete/<int:i>")
def delete(i):
    if i < len(tasks):
        tasks.pop(i)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)
