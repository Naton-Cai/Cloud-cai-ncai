from flask import render_template, request, redirect, url_for
from flask.views import MethodView
import gbstoremodel

class New_Item(MethodView):
    def get(self, store_name, Storeid):
        return render_template('new_item.html')
    
    def post(self,store_name, Storeid):
        """
        Accepts POST requests, and processes the forms then inserts them into the database;
        """
        item_model = gbstoremodel.get_item_model()
        item_model.insert(request.form['ItemName'], request.form['ItemDesc'], request.form['Gold'], Storeid)
        return redirect(url_for('store', store_name=store_name,  Storeid=Storeid))