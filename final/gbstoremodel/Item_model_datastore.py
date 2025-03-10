from google.cloud import datastore
import random
import requests

def from_datastore(entity):
        if not entity:
            return None
        if isinstance(entity, list):
            entity = entity.pop()
        return [entity['ItemName'],entity['ItemDesc'],entity['Gold'], entity['Storeid'], entity.key.id]
    
class ItemModel():
    def __init__(self):
        self.client = datastore.Client('cloud-cai-ncai')

        #preload the data from the open5E API to avoid runtime issues
        self.urllist = []
        for i in range(1,34):
            response = requests.get("https://api.open5e.com/v1/magicitems/?format=json&page="+str(i))
            if response.status_code == 200:
                self.urllist.append(response.json()["results"])
            else:
                print(f"Error: {response.status_code}")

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

        if not ItemName:
            ItemName = "DEFAULT NAME"
        if not ItemDesc:
            ItemDesc = "DEFAULT DESCRIPTION"
        if not Gold:
            Gold = 0
        if not Storeid:
            return False

        key = self.client.key('ItemList')
        rev = datastore.Entity(key, exclude_from_indexes=("ItemDesc",))
        rev.update( {
            'ItemName': ItemName, 
            'ItemDesc': ItemDesc, 
            'Gold': Gold, 
            'Storeid': Storeid,     
            })
        self.client.put(rev)
        return True
    
    def insert_random_items(self, Storeid, count):
        """
        Inserts a specified number of random items into the datastore for a given store.

        Parameters:
        Storeid (int/str): The identifier of the store where items will be inserted.
        count (int): The number of random items to insert.

        Behavior:
        - Randomly selects an item from the available item list (`urllist`).
        - Determines the item's cost based on its rarity:
            - "Common": 50-100 gold
            - "Uncommon": 101-500 gold
            - "Rare": 501-5000 gold
            - "Very Rare": 5001-50000 gold
            - "Legendary": 50000-100000 gold
            - Unknown rarity defaults to 0 gold.
        - Formats the item's name with its rarity and type.
        - Inserts the item into the datastore with its name, description, price, and store ID.

        Note:
        - Assumes `urllist` is a nested list of dictionaries containing item details.
        - Uses the `insert` method to add items to the datastore.
        """
        for i in range(int(count)):
            item = random.choice(random.choice(self.urllist))

            #generates the cost of the item based of the rarity of the item
            match item["rarity"].lower():
                case "common":
                    gold = random.randrange(50,100)
                    rarity = "Common"
                case "uncommon":
                    gold = random.randrange(101,500)
                    rarity = "Uncommon"
                case "rare":
                    gold = random.randrange(501,5000)
                    rarity = "Rare"
                case "very rare":
                    gold = random.randrange(5001,50000)
                    rarity = "Very Rare"
                case "legendary":
                    gold = random.randrange(50000,100000)
                    rarity = "Legendary"
                case _:
                    gold = 0
                    rarity = "Unknown"
            #insert the new item into the datastore
            self.insert(item["name"]+" ("+rarity+" "+item["type"]+")", item["desc"], gold, Storeid)

    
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