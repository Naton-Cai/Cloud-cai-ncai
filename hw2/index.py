from flask import render_template, request, redirect, url_for
from flask.views import MethodView
import gbmodel

class Index(MethodView):
    def get(self):
        model = gbmodel.get_model()
        entries = [dict(song=row[0], genre=row[1], performer=row[2], writer=row[3]) for row in model.select()]

        return render_template('index.html',entries=entries)
    
    
    def post(self):
        """
        Accepts POST requests, and processes the form;
        """
        model = gbmodel.get_model()
        model.insert(request.form['song'], request.form['genre'], request.form['performer'], request.form['writer'], request.form['date_released'], request.form['lyrics'], request.form['rating'], request.form['url'])
        return redirect(url_for('index'))