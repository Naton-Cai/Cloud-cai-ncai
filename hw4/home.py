from flask import render_template, request, redirect, url_for
from flask.views import MethodView

class Home(MethodView):
    def get(self):
        return render_template('home.html')