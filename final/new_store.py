from flask import render_template, request, redirect, url_for
from flask.views import MethodView
import gbstoremodel
import random

class New_store(MethodView):
    def get(self):
        return render_template('new_store.html')
    
    def post(self):
        """
        Accepts POST requests, and processes the forms then inserts them into the database;
        """
        store_model = gbstoremodel.get_store_model()
        item_model = gbstoremodel.get_item_model()
        key = store_model.insert(request.form['StoreName'], request.form['StoreDesc'], request.form['StoreKeepName'], request.form['StoreKeepDesc'], request.form['Gold'])
        item_model.insert_random_items(key, random.randrange(5,11))
        return redirect(url_for('home'))