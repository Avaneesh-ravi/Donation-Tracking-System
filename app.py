from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
from datetime import datetime

app = Flask(__name__)

def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="donation_tracking"
    )

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/donors", methods=["GET", "POST"])
def donors():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        address = request.form["address"]
        cursor.execute("INSERT INTO donors (name, email, phone, address) VALUES (%s, %s, %s, %s)",
                       (name, email, phone, address))
        conn.commit()
        return redirect(url_for("donors"))

    cursor.execute("SELECT * FROM donors")
    donors_list = cursor.fetchall()
    conn.close()
    return render_template("donors.html", donors=donors_list)

@app.route("/donors/edit/<int:donor_id>", methods=["GET", "POST"])
def edit_donor(donor_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == "POST":
        name = request.form["name"]
        email = request.form["email"]
        phone = request.form["phone"]
        address = request.form["address"]
        cursor.execute(
            "UPDATE donors SET name=%s, email=%s, phone=%s, address=%s WHERE id=%s",
            (name, email, phone, address, donor_id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("donors"))
    cursor.execute("SELECT * FROM donors WHERE id=%s", (donor_id,))
    donor = cursor.fetchone()
    conn.close()
    return render_template("edit_donor.html", donor=donor)

@app.route("/donors/delete/<int:donor_id>", methods=["POST"])
def delete_donor(donor_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM donors WHERE id=%s", (donor_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("donors"))

@app.route("/donations", methods=["GET", "POST"])
def donations():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)

    if request.method == "POST":
        donor_id = request.form["donor_id"]
        amount = request.form["amount"]
        donation_date = datetime.strptime(request.form["donation_date"], "%Y-%m-%d")
        cursor.execute("INSERT INTO donations (donor_id, amount, donation_date) VALUES (%s, %s, %s)",
                       (donor_id, amount, donation_date))
        conn.commit()
        return redirect(url_for("donations"))

    cursor.execute("SELECT * FROM donors")
    donors_list = cursor.fetchall()
    cursor.execute("SELECT d.id, d.amount, d.donation_date, donors.name, d.donor_id FROM donations d JOIN donors ON d.donor_id = donors.id")
    donations_list = cursor.fetchall()
    conn.close()
    return render_template("donations.html", donors=donors_list, donations=donations_list)

@app.route("/donations/edit/<int:donation_id>", methods=["GET", "POST"])
def edit_donation(donation_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == "POST":
        donor_id = request.form["donor_id"]
        amount = request.form["amount"]
        donation_date = request.form["donation_date"]
        cursor.execute(
            "UPDATE donations SET donor_id=%s, amount=%s, donation_date=%s WHERE id=%s",
            (donor_id, amount, donation_date, donation_id)
        )
        conn.commit()
        conn.close()
        return redirect(url_for("donations"))
    cursor.execute("SELECT * FROM donors")
    donors_list = cursor.fetchall()
    cursor.execute("SELECT * FROM donations WHERE id=%s", (donation_id,))
    donation = cursor.fetchone()
    conn.close()
    return render_template("edit_donation.html", donation=donation, donors=donors_list)

@app.route("/donations/delete/<int:donation_id>", methods=["POST"])
def delete_donation(donation_id):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM donations WHERE id=%s", (donation_id,))
    conn.commit()
    conn.close()
    return redirect(url_for("donations"))

@app.route("/reports")
def reports():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("""
        SELECT donors.name, SUM(donations.amount) as total_donations
        FROM donations
        JOIN donors ON donations.donor_id = donors.id
        GROUP BY donors.name
    """)
    reports_data = cursor.fetchall()
    total_donations_sum = sum(row['total_donations'] for row in reports_data)
    conn.close()
    return render_template("reports.html", reports=reports_data, total_donations_sum=total_donations_sum)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
