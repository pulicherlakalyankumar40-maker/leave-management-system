from flask import Flask, render_template, request, redirect, session
import mysql.connector

app = Flask(__name__)
app.secret_key = "leave_management_secret"

# Database Connection
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="leave_management"
)

cursor = db.cursor(dictionary=True)


# Home Page
@app.route("/")
def home():
    return redirect("/login")


# Register Page
@app.route("/register", methods=["GET", "POST"])
def register():

    if request.method == "POST":

        name = request.form["name"]
        email = request.form["email"]
        password = request.form["password"]

        query = """
        INSERT INTO users(name,email,password,role)
        VALUES(%s,%s,%s,'Employee')
        """

        cursor.execute(query, (name, email, password))
        db.commit()

        return redirect("/login")

    return render_template("register.html")


# Login Page
@app.route("/login", methods=["GET", "POST"])
def login():

    if request.method == "POST":

        email = request.form["email"]
        password = request.form["password"]

        query = """
        SELECT * FROM users
        WHERE email=%s AND password=%s
        """

        cursor.execute(query, (email, password))
        user = cursor.fetchone()

        if user:

            session["user_id"] = user["id"]
            session["name"] = user["name"]
            session["role"] = user["role"]

            if user["role"] == "Admin":
                return redirect("/admin")

            return redirect("/dashboard")

        return "Invalid Credentials"

    return render_template("login.html")


# Employee Dashboard
@app.route("/dashboard")
def dashboard():

    if "user_id" not in session:
        return redirect("/login")

    user_id = session["user_id"]

    cursor.execute(
        "SELECT COUNT(*) AS total FROM leaves WHERE user_id=%s",
        (user_id,)
    )
    total = cursor.fetchone()["total"]

    cursor.execute(
        "SELECT COUNT(*) AS approved FROM leaves WHERE user_id=%s AND status='Approved'",
        (user_id,)
    )
    approved = cursor.fetchone()["approved"]

    cursor.execute(
        "SELECT COUNT(*) AS pending FROM leaves WHERE user_id=%s AND status='Pending'",
        (user_id,)
    )
    pending = cursor.fetchone()["pending"]

    cursor.execute(
        "SELECT COUNT(*) AS rejected FROM leaves WHERE user_id=%s AND status='Rejected'",
        (user_id,)
    )
    rejected = cursor.fetchone()["rejected"]

    return render_template(
        "dashboard.html",
        total=total,
        approved=approved,
        pending=pending,
        rejected=rejected,
        name=session["name"]
    )


# Apply Leave
@app.route("/apply_leave", methods=["GET", "POST"])
def apply_leave():

    if "user_id" not in session:
        return redirect("/login")

    if request.method == "POST":

        start_date = request.form["start_date"]
        end_date = request.form["end_date"]
        reason = request.form["reason"]

        query = """
        INSERT INTO leaves
        (user_id,start_date,end_date,reason,status)
        VALUES(%s,%s,%s,%s,'Pending')
        """

        cursor.execute(
            query,
            (
                session["user_id"],
                start_date,
                end_date,
                reason
            )
        )

        db.commit()

        return redirect("/view_leaves")

    return render_template("apply_leave.html")


# View Leaves
@app.route("/view_leaves")
def view_leaves():

    if "user_id" not in session:
        return redirect("/login")

    query = """
    SELECT *
    FROM leaves
    WHERE user_id=%s
    ORDER BY leave_id DESC
    """

    cursor.execute(query, (session["user_id"],))
    leaves = cursor.fetchall()

    return render_template(
        "view_leaves.html",
        leaves=leaves
    )


# Admin Dashboard
@app.route("/admin")
def admin():

    if "user_id" not in session:
        return redirect("/login")

    query = """
    SELECT l.leave_id,
           u.name,
           l.start_date,
           l.end_date,
           l.reason,
           l.status
    FROM leaves l
    JOIN users u
    ON l.user_id=u.id
    ORDER BY l.leave_id DESC
    """

    cursor.execute(query)
    leave_requests = cursor.fetchall()

    return render_template(
        "admin_dashboard.html",
        leave_requests=leave_requests
    )


# Approve Leave
@app.route("/approve/<int:leave_id>")
def approve_leave(leave_id):

    query = """
    UPDATE leaves
    SET status='Approved'
    WHERE leave_id=%s
    """

    cursor.execute(query, (leave_id,))
    db.commit()

    return redirect("/admin")


# Reject Leave
@app.route("/reject/<int:leave_id>")
def reject_leave(leave_id):

    query = """
    UPDATE leaves
    SET status='Rejected'
    WHERE leave_id=%s
    """

    cursor.execute(query, (leave_id,))
    db.commit()

    return redirect("/admin")


# Logout
@app.route("/logout")
def logout():

    session.clear()

    return redirect("/login")


if __name__ == "__main__":
    app.run(debug=True)