from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import json
from flask import session


app = Flask(__name__)

app.secret_key = "super_secret_arkonix_key"

ADMIN_LOGIN = "admin"
ADMIN_PASSWORD = "arkonix123"

# ---------- БД ----------
def get_db():
    return sqlite3.connect("database.db")


# ---------- Отправка письма ----------
def send_order_email(order):
    sender_email = "bott76392@gmail.com"
    sender_password = "svwo vaez zoxe kspu"
    receiver_email = "bott76392@gmail.com"

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Subject'] = f"Новый заказ от {order['first_name']} {order['last_name']}"

    services_list = ""
    try:
        services = json.loads(order['services'])
        for item in services:
            services_list += f"{item['name']} - {item['price']} грн\n"
    except:
        services_list = order['services']

    body = f"""
Новый заказ:

Имя: {order['first_name']}
Фамилия: {order['last_name']}
Телефон: {order['phone']}
Telegram: {order['telegram']}
Email: {order['email']}

Услуги:
{services_list}
"""
    msg.attach(MIMEText(body, 'plain'))

    try:
        with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
            server.login(sender_email, sender_password)
            server.send_message(msg)
    except Exception as e:
        print("Ошибка почты:", e)


# ---------- Главная ----------
@app.route('/')
def index():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT first_name, last_name, rating, comment, created_at
        FROM reviews
        ORDER BY created_at DESC
    """)
    reviews = cursor.fetchall()

    db.close()
    return render_template("index.html", reviews=reviews)


# ---------- Добавить отзыв ----------
@app.route('/add-review', methods=['POST'])
def add_review():
    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        INSERT INTO reviews (first_name, last_name, rating, comment)
        VALUES (?, ?, ?, ?)
    """, (
        request.form['first_name'],
        request.form['last_name'],
        request.form['rating'],
        request.form['comment']
    ))

    db.commit()
    db.close()
    return redirect(url_for('index'))


# ---------- Страницы ----------
@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/team')
def team():
    return render_template('team.html')

@app.route('/contacts')
def contacts():
    return render_template('contacts.html')

@app.route('/terms')
def terms():
    return render_template('terms.html')

@app.route('/privacy')
def privacy():
    return render_template('privacy.html')


# ---------- Заказ ----------
@app.route('/checkout', methods=['GET', 'POST'])
def checkout():
    if request.method == 'POST':
        db = get_db()
        cursor = db.cursor()

        cursor.execute("""
            INSERT INTO orders 
            (first_name, last_name, phone, telegram, email, services)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            request.form['first_name'],
            request.form['last_name'],
            request.form['phone'],
            request.form['telegram'],
            request.form['email'],
            request.form['services']
        ))

        db.commit()
        db.close()

        send_order_email(request.form)
        return redirect(url_for('success'))

    return render_template('checkout.html')


@app.route('/success')
def success():
    return render_template('success.html')

@app.route('/admin', methods=['GET', 'POST'])
def admin():
    if request.method == 'POST':
        if request.form['login'] == ADMIN_LOGIN and request.form['password'] == ADMIN_PASSWORD:
            session['admin'] = True
            return redirect(url_for('admin_panel'))

    return render_template('admin_login.html')


@app.route('/admin/panel')
def admin_panel():
    if not session.get('admin'):
        return redirect(url_for('admin'))

    db = get_db()
    cursor = db.cursor()

    cursor.execute("""
        SELECT id, first_name, last_name, rating, comment, created_at
        FROM reviews
        ORDER BY created_at DESC
    """)
    reviews = cursor.fetchall()

    db.close()
    return render_template('admin_panel.html', reviews=reviews)


@app.route('/admin/delete-review/<int:review_id>')
def delete_review(review_id):
    if not session.get('admin'):
        return redirect(url_for('admin'))

    db = get_db()
    cursor = db.cursor()

    cursor.execute("DELETE FROM reviews WHERE id = ?", (review_id,))
    db.commit()
    db.close()

    return redirect(url_for('admin_panel'))


@app.route('/admin/logout')
def admin_logout():
    session.pop('admin', None)
    return redirect(url_for('index'))

if __name__ == "__main__":
    app.run(debug=True)
