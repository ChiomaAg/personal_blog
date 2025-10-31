from flask import Flask, render_template, request, flash, redirect, url_for, session
import json
import os

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

# ----------------------helpers---------------------------------------------------------
ARTICLES_DIR = "articles"

# function for getting articles


def grab_articles():
    articles = []
    for filename in os.listdir(ARTICLES_DIR):
        if filename.endswith(".json"):
            filepath = os.path.join(ARTICLES_DIR, filename)
            with open(filepath, "r") as f:
                try:
                    data = json.load(f)
                    data["filename"] = filename
                    articles.append(data)
                except json.JSONDecodeError:
                    print(f"⚠️ Skipping bad file: {filename}")

    # Sort by date (latest first)
    articles.sort(key=lambda x: x["date"], reverse=True)
    return articles

# -----------------------endpoints-----------------------------------------------------------------


@app.route('/')
def home():
    articles = grab_articles()
    return render_template('home.html', articles=articles)


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == 'admin' and password == 'password':
            session['user'] = username
            flash("Logged in successfully!", "success")
            return redirect(url_for('admin'))
        else:
            flash("Invalid username or password.", "error")
            return redirect(url_for('login'))

    return render_template('login.html')

@app.route('/logout')
def logout():
    session.pop('user', None)
    flash("You have been logged out.", "info")
    return redirect(url_for('home'))

@app.route('/new_article')
def new_article():
    return render_template('new.html')


@app.route('/delete_article/<filename>', methods=['POST', 'GET'])
def delete_article(filename):
    filepath = os.path.join(ARTICLES_DIR, filename)
    if os.path.exists(filepath):
        os.remove(filepath)
        flash("Article deleted", "error")
    return redirect(url_for('admin'))


@app.route('/edit_article/<filename>', methods=['GET', 'POST'])
def edit_article(filename):
    filepath = os.path.join(ARTICLES_DIR, filename)
    if not os.path.exists(filepath):
        flash("Article not found!", "error")
        return redirect(url_for('admin'))

    if request.method == 'POST':
        title = request.form['title']
        date = request.form['date']
        content = request.form['content']

        updated_article = {
            "title": title,
            "date": date,
            "content": content
        }
        with open(filepath, "w") as f:
            json.dump(updated_article, f, indent=4)

    with open(filepath, "r") as f:
        article = json.load(f)

    return render_template('edit.html', article=article, filename=filename)


@app.route('/admin')
def admin():
    articles = grab_articles()
    return render_template('admin.html', articles=articles)


@app.route('/view_article/<filename>')
def view_article(filename):
    filepath = os.path.join(ARTICLES_DIR, filename)
    if not os.path.exists(filepath):
        flash("Article not found!", "error")
        return redirect(url_for('home'))

    with open(filepath, "r") as f:
        article = json.load(f)

    if 'user' in session and session['user'] == 'admin':
        back_url = url_for('admin')
    else:
        back_url = url_for('home')

    return render_template('article.html', article=article, back_url=back_url)


@app.route('/new', methods=['GET', 'POST'])
def new():
    if request.method == 'POST':
        title = request.form['title']
        date = request.form['date']
        content = request.form['content']

        data = {
            "title": title,
            "date": date,
            "content": content
        }

        safe_title = title.replace(" ", "_").replace("/", "-")
        safe_date = date.replace(" ", "_").replace("/", "-")
        filename = f"{safe_date}_{safe_title}.json"
        filepath = os.path.join(ARTICLES_DIR, filename)

        try:
            with open(filepath, "x") as f:
                json.dump(data, f, indent=4)
                flash("Article saved successfully!", "success")
                return redirect(url_for('admin'))
        except Exception as e:
            flash(f"Error saving article: {e}", "error")
            return redirect(url_for('new'))

    return render_template('new.html')


if __name__ == '__main__':
    app.run(debug=True)
