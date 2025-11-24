from flask import Flask, render_template, request, redirect, url_for
import csv
import os
from collections import Counter

app = Flask(__name__)
CSV_FILE = 'participants.csv'

# Ensure CSV exists
if not os.path.exists(CSV_FILE):
    with open(CSV_FILE, 'w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(['Name', 'Sport', 'Age'])

def read_csv():
    participants = []
    try:
        with open(CSV_FILE, 'r', newline='', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if row:
                    participants.append({
                        "name": row["Name"],
                        "sport": row["Sport"],
                        "age": row["Age"]
                    })
    except PermissionError:
        print("Error: Permission denied while reading participants.csv.")
    return participants

def save_to_csv(name, sport, age):
    try:
        with open(CSV_FILE, 'a', newline='', encoding='utf-8') as file:
            writer = csv.writer(file)
            writer.writerow([name, sport, age])
    except PermissionError:
        print("Error: Permission denied while writing to participants.csv.")

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        name = request.form['name']
        sport = request.form['sport']
        age = request.form['age']
        save_to_csv(name, sport, age)
        return redirect(url_for('participants_list'))
    return render_template('register.html')

@app.route('/participants')
def participants_list():
    participants = read_csv()
    sports = [p['sport'] for p in participants]
    freq = Counter(sports)
    labels = list(freq.keys())
    values = list(freq.values())
    return render_template('participants.html', participants=participants, labels=labels, values=values)


@app.route('/analytics')
def analytics():
    participants = read_csv()
    sports = [p['sport'] for p in participants]
    freq = Counter(sports)
    labels = list(freq.keys())
    values = list(freq.values())
    return render_template('analytics.html', labels=labels, values=values)

if __name__ == '__main__':
    app.run(debug=True)

