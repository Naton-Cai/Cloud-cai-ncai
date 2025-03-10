from flask import render_template, request, redirect, url_for
from flask.views import MethodView
import gbstoremodel

class Store(MethodView):
    def get(self, store_name, Storeid):
        itemmodel = gbstoremodel.get_item_model()
        storemodel = gbstoremodel.get_store_model()
        entries = [dict(Itemname=row[0], ItemDesc=row[1], Gold=row[2], key=row[4]) for row in itemmodel.select_Storeid(Storeid)]

        store_entry =  storemodel.select_Storeid(Storeid)
        return render_template('store.html',entries=entries, store_entry=store_entry)
    
    def post(self, store_name, Storeid):
        itemmodel = gbstoremodel.get_item_model()
        storemodel = gbstoremodel.get_store_model()

        action = request.form.get('action', '')
        print("ACTION:",action)
        if action == 'Update':
            #update the gold amount
            storemodel.update_gold(request.form['storekey'], int(request.form['Gold']))
        if action == 'Sell':
            #delete the gold amount of the store before deleting the item
            storemodel.update_gold(request.form['storekey'], int(request.form['Gold']))
            itemmodel.delete(request.form['key'])
        if action == 'Delete':
            #delete the deleting the item
            itemmodel.delete(request.form['key'])
        if action == 'RandomItems':
            #insert a number of random items pulled from the D&D API
            itemmodel.insert_random_items(request.form['storekey'], min(int(request.form['count']), 25))

        entries = [dict(Itemname=row[0], ItemDesc=row[1], Gold=row[2], key=row[4]) for row in itemmodel.select()]

        store_entry =  storemodel.select_Storeid(Storeid)
        return render_template('store.html',entries=entries, store_entry=store_entry)