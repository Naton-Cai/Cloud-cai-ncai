from flask import render_template, request, redirect, url_for
from flask.views import MethodView
import gbstoremodel

class Store(MethodView):
    def get(self, store_name, store_id):
        model = gbstoremodel.get_item_model()
        if not model:
            print("FALSE")
        print(store_name)
        entries = [dict(Itemname=row[0], ItemDesc=row[1], Gold=row[2], key=row[3]) for row in model.select_Storeid(store_id)]
        return render_template('store.html',entries=entries,store_name=store_name, store_id=store_id)
    
    def post(self, ItemName, ItemDesc, Gold, Storeid):
        model = gbstoremodel.get_item_model()
        entries = [dict(Itemname=row[0], ItemDesc=row[1], Gold=row[2], key=row[3]) for row in model.select()]
        return render_template('store.html',entries=entries)