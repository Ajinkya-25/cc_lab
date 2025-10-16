from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "supersecretkey"  # required for session management

@app.route('/')
def home():
    # If logged in, show home page
    if "user" in session:
        return render_template("home.html", username=session["user"])
    return redirect(url_for('login'))

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        # No credentials check — any user can log in
        session["user"] = username
        return redirect(url_for('home'))

    return render_template("login.html")

@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
