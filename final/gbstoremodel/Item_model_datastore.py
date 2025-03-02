from google.cloud import datastore
import os
import random

def from_datastore(entity):
        if not entity:
            return None
        if isinstance(entity, list):
            entity = entity.pop()
        return [entity['ItemName'],entity['ItemDesc'],entity['Gold'], entity['Storeid'], entity.key.id]

class ItemModel():
    def __init__(self):
        self.client = datastore.Client('cloud-cai-ncai')

    def select(self):
        query = self.client.query(kind = 'ItemList')
        entities = list(map(from_datastore,query.fetch()))
        return entities
    
    def select_Storeid(self, storeid):
        client = datastore.Client()
        query = client.query(kind='ItemList')
        query.add_filter('Storeid', '=', storeid)
        entities = list(map(from_datastore,query.fetch()))
        
        return entities
    
    #inserts a new entity
    def insert(self, ItemName, ItemDesc, Gold, Storeid):
        key = self.client.key('ItemList')
        rev = datastore.Entity(key)
        rev.update( {
            'ItemName': ItemName, 
            'ItemDesc': ItemDesc, 
            'Gold': Gold, 
            'Storeid': Storeid,     
            })
        self.client.put(rev)
        return True
    
    #deletes from the datastore based on the numerical id of the entity
    def delete(self, keyid):
        """
        Deletes an entry from the database
        :param keyid: String
        :return: None
        """
        key = self.client.key('ItemList', int(keyid))
        self.client.delete(key)

    #deletes all entries with a shared keyid
    def delete_all(self, store_id):
        query = self.client.query(kind='ItemList')
        query.add_filter('Storeid', '=', store_id)

        # Run the query and delete matching entities
        for entity in query.fetch():
            self.client.delete(entity.key)
            print(f"Deleted entity with key: {entity.key}")