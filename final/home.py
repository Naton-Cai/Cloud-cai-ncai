from flask import render_template, request, redirect, url_for
from flask.views import MethodView
import gbstoremodel

class Home(MethodView):
    def get(self):
        model = gbstoremodel.get_store_model()
        entries = [dict(StoreName=row[0], StoreDesc=row[1], StoreKeepName=row[2], StoreKeepDesc=row[3], Gold=row[4], key=row[5]) for row in model.select()]
        return render_template('home.html',entries=entries)

    def post(self):
        """
        Accepts POST requests, and processes the form then call redirect to the update page or calls the delete function depending on the action type
        """
        storemodel = gbstoremodel.get_store_model()
        itemmodel = gbstoremodel.get_item_model()

        action = request.form.get('action', '')
        
        if action == 'Update':
            #redirects to the update store page
            return redirect(url_for('update_store',key=request.form['key'], StoreName=request.form['StoreName'], StoreDesc=request.form['StoreDesc'], StoreKeepName=request.form['StoreKeepName'], StoreKeepDesc=request.form['StoreKeepDesc'], Gold=request.form['Gold']))
        if action == 'Delete':
            #delete the item entiries tied to the store before deleting the store
            itemmodel.delete_all(request.form['key']) 
            storemodel.delete(request.form['key'])

        entries = [dict(StoreName=row[0], StoreDesc=row[1], StoreKeepName=row[2], StoreKeepDesc=row[3], Gold=row[4], key=row[5]) for row in storemodel.select()]
        return render_template('home.html',entries=entries)



