from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Database setup
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///memes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# Database model
class Meme(db.Model):
    id = db.Column(db.Integer, primary_key = True)
    title = db.Column(db.String(100), nullable = False)
    image_url = db.Column(db.String(300), nullable = False)

# Routes
@app.route('/')

def home():
    memes = Meme.query.all()
    return render_template('index.html', memes = memes)

@app.route('/add', methods = ['GET', 'POST'])

def add_meme():
    if request.method == 'POST':
        title = request.form['title']
        image_url = request.form['image_url']
        new_meme = Meme(title = title, image_url = image_url)
        db.session.add(new_meme)
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('add.html')

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug = True)


