from flask import Flask, request

import os

app = Flask(__name__)

DATA_DIR = "/data"
DATA_FILE = os.path.join(DATA_DIR, "employees.txt")

os.makedirs(DATA_DIR, exist_ok=True)


@app.route("/")
def home():

    employees = []

    if os.path.exists(DATA_FILE):

        with open(DATA_FILE, "r") as file:
            employees = file.readlines()

    employee_list = ""

    for employee in employees:

        employee_list += f"<li>{employee.strip()}</li>"

    return f"""

    <html>

        <head>

            <title>Employee Management Portal</title>

        </head>

        <body style="font-family:Arial;text-align:center;margin-top:50px;">

            <h1>Employee Management Portal</h1>

            <h2>Kubernetes Persistent Volume Project</h2>

            <h3>Version : v1</h3>

            <hr>

            <form action="/add" method="post">

                <input type="text" name="employee" placeholder="Enter Employee Name" required>

                <button type="submit">Add Employee</button>

            </form>

            <hr>

            <h2>Employee List</h2>

            <ul style="list-style:none;">

                {employee_list}

            </ul>

        </body>

    </html>

    """


@app.route("/add", methods=["POST"])
def add_employee():

    employee = request.form["employee"]

    with open(DATA_FILE, "a") as file:

        file.write(employee + "\n")

    return f"""

    <html>

        <body style="font-family:Arial;text-align:center;margin-top:100px;">

            <h2>Employee Added Successfully</h2>

            <a href="/">Back</a>

        </body>

    </html>

    """


if __name__ == "__main__":

    app.run(host="0.0.0.0", port=5000)
