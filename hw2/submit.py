from flask import render_template, request, redirect, url_for
from flask.views import MethodView
import gbmodel

class Submit(MethodView):
    def get(self):
        return render_template('submit.html')
    
    def post(self):
        """
        Accepts POST requests, and processes the forms then inserts them into the database;
        """
        model = gbmodel.get_model()
        model.insert(request.form['song'], request.form['genre'], request.form['performer'], request.form['writer'], request.form['date_released'], request.form['lyrics'], request.form['rating'], request.form['url'])
        return redirect(url_for('index'))
