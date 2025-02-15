from flask import render_template, request, redirect, url_for
from flask.views import MethodView
import gbmodel

class Index(MethodView):
    def get(self):
        model = gbmodel.get_model()
        entries = [dict(song=row[0], genre=row[1], performer=row[2], writer=row[3], date_released=row[4],lyrics=row[5],rating=row[6], url=row[7], id=row[8] ) for row in model.select()]
        return render_template('index.html',entries=entries)
    
    def post(self):
        """
        Accepts POST requests, and processes the form then call the delete function of the model to remove the specific entry from the database;
        """
        model = gbmodel.get_model()
        model.delete(request.form['song'], request.form['genre'], request.form['performer'], request.form['writer'], request.form['date_released'], request.form['lyrics'], request.form['rating'], request.form['url'])
        entries = [dict(song=row[0], genre=row[1], performer=row[2], writer=row[3], date_released=row[4],lyrics=row[5],rating=row[6], url=row[7] ) for row in model.select()]
        return render_template('index.html',entries=entries)
    
