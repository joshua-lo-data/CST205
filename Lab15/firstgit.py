# Jin Lo / CST205 / Lab 15 - Flask, Part 1 / March 25, 2026

from flask import Flask, render_template
from flask_bootstrap import Bootstrap5

app = Flask(__name__)
bootstrap = Bootstrap5(app)


# Task 2 - Hello World (no templates)
@app.route('/')
def index():
    return """
    <h1>Hello World!</h1>
    <h2>Classmate Favorite Acronyms</h2>
    <p>Jin : ROFL - Rolling On the Floor Laughing</p>
    <p>Chris : FR - For Real</p>
    <p>Willa : IMO - In My Opinion</p>
    """


# Task 3 - Route using first name, renders template
@app.route('/jin')
def jin():
    return render_template('template.html',
        name='Jin',
        acronym='ROFL',
        meaning='Rolling On the Floor Laughing')


if __name__ == '__main__':
    app.run(debug=True)