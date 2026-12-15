from flask import Flask, request , redirect
from markupsafe import escape

app = Flask(__name__)

task= []

PAGE = """
<h1> to do list </h1>
<form method = "post" action= "/add"
    <input name = "task">
    <button>add</button>
    
</form>       """

@app.route("/")
def home():
    html = PAGE
    for i in range(len(task)):
        link = f"/delete/{i}"
        html += f"<p>{task[i]}"
        html += f"<a href='{link}'>X</a></p>"
    return html