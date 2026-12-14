from flask import Flask
import pandas as pd

app = Flask(__name__)

data = {
    "Name": ["deepak ", "ranu", "shatu"],
    "maths":[100,55,62],
    "eng":[55,68,89],
    "Science":[56,89,63],
}

df = pd.DataFrame(data)
subs = ["maths", "eng", "Science"]

# Calculate total and percentage
df["total"] = df[subs].sum(axis=1)
df["percent"] = (df["total"] / 3).round(2)


@app.route("/")
def home():
    return df.to_html(index=False)


@app.route("/topper")
def topper():
    top = df[df["percent"] >= 80]
    return top.to_html(index=False)


@app.route("/stats")
def stats():
    avg = df[subs].mean().round(2)
    return avg.to_frame("avg").to_html()


@app.route("/student/<name>")
def student(name):
    # Clean whitespace and match case-insensitively against the "Name" column
    row = df[df["Name"].str.strip().str.lower() == name.strip().lower()]
    if row.empty:
        return "Student not found"
    return row.to_html(index=False)


if __name__ == "__main__":
    app.run(debug=True)
