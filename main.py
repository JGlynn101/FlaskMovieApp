from flask import Flask, render_template, redirect, url_for, request, abort
from flask_bootstrap import Bootstrap5
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
import os
from sqlalchemy import Integer, String, Float
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import requests

'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''
class Base(DeclarativeBase):
  pass

class MovieForm(FlaskForm):
    rating = StringField('Your Rating Out of 10 e.g. 7.5', validators=[DataRequired()])
    review = StringField('Your Review', validators=[DataRequired()])
    submit = SubmitField('Done')

class FindMovieForm(FlaskForm):
    title = StringField('Title', validators=[DataRequired()])
    submit = SubmitField('Add Movie')

app = Flask(__name__)
os.makedirs(app.instance_path, exist_ok=True)
db_path = os.path.join(app.instance_path, "Movies.db")
app.config["SQLALCHEMY_DATABASE_URI"] = f"sqlite:///{db_path}"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

# CREATE DB
app.config['SECRET_KEY'] = os.environ["SECRET_KEY"]
Bootstrap5(app)
db = SQLAlchemy(model_class=Base)
db.init_app(app)

class Movie(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250))
    year: Mapped[int] = mapped_column(Integer, nullable=True)
    description: Mapped[str] = mapped_column(String(500), nullable=True )
    rating: Mapped[float] = mapped_column(Float, nullable=True)
    ranking: Mapped[int] = mapped_column(Integer, nullable=True)
    review: Mapped[str] = mapped_column(String(250), nullable=True)
    img_url: Mapped[str] = mapped_column(String(250), nullable=True )

    def __repr__(self):
        return f'<Movie {self.title}>'

# CREATE TABLE
with app.app_context():
    db.create_all()
    # movie = db.get_or_404(Movie,1)
    # movie.img_url = "https://image.tmdb.org/t/p/w500/tjrX2oWRCM3Tvarz38zlZM7Uc10.jpg"
    # second_movie = Movie(
    #     title="Avatar The Way of Water",
    #     year=2022,
    #     description="Set more than a decade after the events of the first film, learn the story of the Sully family (Jake, Neytiri, and their kids), the trouble that follows them, the lengths they go to keep each other safe, the battles they fight to stay alive, and the tragedies they endure.",
    #     rating=7.3,
    #     ranking=9,
    #     review="I liked the water.",
    #     img_url="https://image.tmdb.org/t/p/w500/t6HIqrRAclMCA60NsSmeqe9RmNV.jpg"
    # )
    # db.session.add(second_movie)
    # db.session.commit()



@app.route("/")
def home():
    movies = db.session.execute(db.select(Movie).order_by(Movie.rating.desc())).scalars().all()
    return render_template("index.html", movies=movies)

@app.route("/edit/<int:id>", methods=['GET', 'POST'])
def edit(id):
    movie = db.get_or_404(Movie, id)
    form = MovieForm(obj=movie)
    if form.validate_on_submit():
        # update model from form
        try:
            movie.rating = float(form.rating.data)
        except ValueError:
            form.rating.errors.append("Please enter a numeric rating, e.g., 7.5")
            return render_template("edit.html", form=form, movie=movie)
        movie.review = form.review.data
        db.session.commit()
        return redirect(url_for('home'))
        # GET or failed validation
    return render_template("edit.html", form=form, movie=movie)

@app.route("/delete/<int:id>" , methods=['POST'])
def delete(id):
    movie = db.get_or_404(Movie, id)
    db.session.delete(movie)
    db.session.commit()
    return redirect(url_for('home'))

@app.route("/add", methods=["GET", "POST"])
def add():
    form = FindMovieForm()
    if form.validate_on_submit():
        title = form.title.data

        url = "https://api.themoviedb.org/3/search/movie"
        params = {
            "query": f"{title}",
            "include_adult": "false",
            "language": "en-US",
            "page": 1
        }
        headers = {
            "accept": "application/json",
               "Authorization": f"Bearer {os.environ['BEARER_TOKEN']}"
        }
        response = requests.get(url, headers=headers, params=params).json()
        movies = response["results"]
        return render_template("select.html", movies=movies)
    return render_template("add.html", form=form)

@app.route("/find_movie/<int:id>", methods=["GET", "POST"])
def find_movie(id):
    url = f"https://api.themoviedb.org/3/movie/{id}"
    params = {
        "language" :"en-US"
    }
    headers = {
        "accept": "application/json",
        "Authorization": f"Bearer {os.environ['BEARER_TOKEN']}"
    }
    response = requests.get(url, headers=headers, params=params).json()
    poster_path = response["poster_path"]
    img_url = f"https://image.tmdb.org/t/p/original{poster_path}" if poster_path else None
    year = int(response["release_date"].split("-")[0]) if response.get("release_date") else None
    description= response["overview"]
    new_movie = Movie(title=response["title"], img_url=img_url, year=year, description=description)
    print(new_movie.title, new_movie.img_url, new_movie.year, new_movie.description)
    db.session.add(new_movie)
    db.session.commit()
    return redirect(url_for("edit", id=new_movie.id))
if __name__ == '__main__':
    app.run(debug=True)
