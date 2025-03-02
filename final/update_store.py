from flask import render_template, request, redirect, url_for
from flask.views import MethodView
import gbstoremodel

class Update_store(MethodView):
    def get(self):
        #print(request.args['StoreName'])
        return render_template('update_store.html', key=request.args['key'], StoreName=request.args['StoreName'], StoreDesc=request.args['StoreDesc'], StoreKeepName=request.args['StoreKeepName'], StoreKeepDesc=request.args['StoreKeepDesc'], Gold=request.args['Gold'])
    
    def post(self):
        """
        Accepts POST requests, and processes the forms then inserts them into the database;
        """
        store_model = gbstoremodel.get_store_model()
        store_model.update(request.form['key'],request.form['StoreName'], request.form['StoreDesc'], request.form['StoreKeepName'], request.form['StoreKeepDesc'], request.form['Gold'])
        return redirect(url_for('home'))