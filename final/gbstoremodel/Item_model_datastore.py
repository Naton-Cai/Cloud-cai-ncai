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
        """
        Retrieves all items associated with a given Store ID from the Datastore.

        This method queries the Datastore for entities of kind 'ItemList' where the 'Storeid' 
        matches the provided store ID.

        Args:
            storeid (int or str): The identifier of the store to filter items by.

        Returns:
            list: A list of entities that match the specified Store ID.
        """
        client = datastore.Client()
        query = client.query(kind='ItemList')
        query.add_filter('Storeid', '=', storeid)
        entities = list(map(from_datastore,query.fetch()))
        
        return entities
    
    #inserts a new entity
    def insert(self, ItemName, ItemDesc, Gold, Storeid):
        """
        Inserts a new entity into the Datastore.

        This method creates a new entity with the given attributes and stores it in the Datastore 
        under the kind 'ItemList'.

        Args:
            ItemName (str): The name of the item.
            ItemDesc (str): A description of the item.
            Gold (int or float): The cost of the item in gold.
            Storeid (int or str): The identifier of the store associated with the item.

        Returns:
            bool: Returns True upon successful insertion of the entity.
        """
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
        Deletes an entry from the ItemList database
        :param keyid: String
        :return: None
        """
        key = self.client.key('ItemList', int(keyid))
        self.client.delete(key)

    #deletes all entries with a shared keyid
    def delete_all(self, store_id):
        """
        Deletes all items associated with a given Store ID from the Datastore.

        This method queries the Datastore for entities of kind 'ItemList' where the 'Storeid' 
        matches the provided store ID. It then deletes all matching entities.

        Args:
            store_id (int or str): The identifier of the store for which all associated items should be deleted.
        
        """
        query = self.client.query(kind='ItemList')
        query.add_filter('Storeid', '=', int(store_id))
        # Run the query and delete matching entities
        for entity in query.fetch():
            self.client.delete(entity.key)
            #print(f"Deleted entity with key: {entity.key}")