# Copyright 2016 Google Inc.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

from google.cloud import datastore
import google.generativeai as genai
import os
import random

def from_datastore(entity):
    """Converts a Datastore entity into the expected application format.

    Google Cloud Datastore typically returns entities in the following format:
        [Entity{key: (kind, id), prop: val, ...}]

    This function extracts relevant properties and returns them as a list in the following order:
        [StoreName, StoreDesc, StoreKeepName, StoreKeepDesc, Gold, StoreID]

    Args:
        entity (google.cloud.datastore.entity.Entity or list): A Datastore entity 
        representing a store, or a list of entities.

    Returns:
        list or None: A list containing:
            - StoreName (str): The name of the store.
            - StoreDesc (str): A description of the store.
            - StoreKeepName (str): The name of the storekeeper.
            - StoreKeepDesc (str): A description of the storekeeper.
            - Gold (str/int): The amount of gold available in the store.
            - StoreID (int): The unique identifier of the store.
        Returns None if the entity is not found.
    """
    if not entity:
        return None
    if isinstance(entity, list):
        entity = entity.pop()
    return [entity['StoreName'],entity['StoreDesc'],entity['StoreKeepName'],entity['StoreKeepDesc'],entity['Gold'], entity.key.id]


class StoreModel():
    def __init__(self):
        self.client = datastore.Client('cloud-cai-ncai')

        # Configure API key
        genai.configure(api_key=os.getenv("GEMINIAPI"))
        # Define the model
        self.model = genai.GenerativeModel("gemini-2.0-flash")


    def select(self):
        """
        selects and returns all the store entries.

        Args:
            None

        Returns:
            A list of datastore store entries
        Raises:
            DatabaseError: If there is an issue with the database connection or insertion.
        """
        query = self.client.query(kind = 'StoreList')
        entities = list(map(from_datastore,query.fetch()))
        return entities
    
    def select_Storeid(self, keyid):
        """
        selects and returns the store entry of matching keyid.

        Args:
            keyid (str): the id of the store.
            Gold (str): The amount of gold available in the store.

        Returns:
            A database store entity
        Raises:
            DatabaseError: If there is an issue with the database connection or insertion.
        """
        client = datastore.Client()
        key = self.client.key('StoreList', int(keyid))
        entity = client.get(key)
        return entity
    

    #inserts a new entity
    def insert(self, StoreName, StoreDesc, StoreKeepName, StoreKeepDesc, Gold):
        """
        Inserts a new store entry into the database.

        Args:
            StoreName (str): The name of the store.
            StoreDesc (str): A description of the store.
            StoreKeepName (str): The name of the storekeeper.
            StoreKeepDesc (str): A description of the storekeeper.
            Gold (str): The amount of gold available in the store.
            URL (str): An optional URL related to the store.

        Returns:
            Bool
        Raises:
            DatabaseError: If there is an issue with the database connection or insertion.
        """

        # Configure API key
        genai.configure(api_key=os.getenv("GEMINIAPI"))

        # Define the model
        model = genai.GenerativeModel("gemini-2.0-flash")  # or "gemini-2.0-pro", "gemini-2.0-flash"

        # Generate an entry if an entry is empty
        if not StoreName:
            response = model.generate_content("Generate one unique singular name for a D&D magic shop. Do not include text markdowns or generate an image..")
            StoreName = response.text if response else "Default Magic Shop Name"
        if not StoreDesc:
            response = model.generate_content("Generate a text description for a D&D magic shop named " + StoreName + ". Do not include text markdowns or generate an image.")
            StoreDesc = response.text if response else "Default Magic Shop Description"
        if not StoreKeepName:
            response = model.generate_content("Generate one unique singular name for a D&D magic shopkeeper for a D&D magic shop named " + StoreName + ". " + StoreDesc + " Do not include text markdowns or generate an image.")
            StoreKeepName = response.text if response else "Default Magic Shop Keep Name"
        if not StoreKeepDesc:
            response = model.generate_content("Generate a text description for a D&D magic shopkeeper named " + StoreKeepName + " with a diverse D&D race and who runs the D&D magic shop named " + StoreName + ". " + StoreDesc + " Do not include text markdowns or generate an image.")
            StoreKeepDesc = response.text if response else "Default Magic Shop Keep Description"
        if not Gold:
            Gold = random.randint(500, 50000)

        key = self.client.key('StoreList')
        rev = datastore.Entity(key)
        rev.update( {
            'StoreName': StoreName, 
            'StoreDesc': StoreDesc, 
            'StoreKeepName': StoreKeepName, 
            'StoreKeepDesc': StoreKeepDesc, 
            'Gold': Gold, 
            })
        self.client.put(rev)
        return rev.key.id
    
    #deletes from the datastore based on the numerical id of the entity
    def delete(self, keyid):
        """
        Deletes an entry from the database
        :param keyid: String
        :return: None
        """
        key = self.client.key('StoreList', int(keyid))
        self.client.delete(key)

    def update(self, keyid, StoreName, StoreDesc, StoreKeepName, StoreKeepDesc, Gold):
        """
        Updates an existing store entry in the database.

        Args:
            keyid (int or str): The unique identifier (key) of the store entry to be updated.
            StoreName (str, optional): The new name of the store. Defaults to None.
            StoreDesc (str, optional): The new description of the store. Defaults to None.
            StoreKeepName (str, optional): The new name of the storekeeper. Defaults to None.
            StoreKeepDesc (str, optional): The new description of the storekeeper. Defaults to None.
            Gold (str, optional): The new amount of gold available in the store. Defaults to None.

        Returns:
            bool: True if the update was successful, False otherwise.

        Raises:
            DatabaseError: If there is an issue with the database connection or update.
        """
        # Retrieve the entity based on the key
        key = self.client.key('StoreList', int(keyid))
        entity = self.client.get(key)


        print(type(Gold))
        if not entity:
            # If the entity doesn't exist, return False
            return False

        # Generate an entry if an entry is empty
        if not StoreName:
            response = self.model.generate_content("Generate one unique singular name for a D&D magic shop. Do not include text markdowns or generate an image..")
            StoreName = response.text if response else "Default Magic Shop Name"
        if not StoreDesc:
            response = self.model.generate_content("Generate a text description for a D&D magic shop named " + StoreName + ". Do not include text markdowns or generate an image.")
            StoreDesc = response.text if response else "Default Magic Shop Description"
        if not StoreKeepName:
            response = self.model.generate_content("Generate one unique singular name for a D&D magic shopkeeper for a D&D magic shop named " + StoreName + ". " + StoreDesc + " Do not include text markdowns or generate an image.")
            StoreKeepName = response.text if response else "Default Magic Shop Keep Name"
        if not StoreKeepDesc:
            response = self.model.generate_content("Generate a text description for a D&D magic shopkeeper named " + StoreKeepName + " with a diverse D&D race and who runs the D&D magic shop named " + StoreName + ". " + StoreDesc + " Do not include text markdowns or generate an image.")
            StoreKeepDesc = response.text if response else "Default Magic Shop Keep Description"
        if not Gold:
            Gold = random.randint(500, 50000) 
        
        entity['StoreName'] = StoreName
        entity['StoreDesc'] = StoreDesc
        entity['StoreKeepName'] = StoreKeepName
        entity['StoreKeepDesc'] = StoreKeepDesc
        entity['Gold'] = Gold

        # Save the updated entity back to Datastore
        self.client.put(entity)
        return True

    def update_gold(self, keyid, Gold):
        """
        Updates an existing store entry by adding a gold amount in the database.

        Args:
            keyid (int or str): The unique identifier (key) of the store entry to be updated.
            Gold (str, optional): The new amount of gold available in the store. Defaults to None.

        Returns:
            bool: True if the update was successful, False otherwise.

        Raises:
            DatabaseError: If there is an issue with the database connection or update.
        """
        key = self.client.key('StoreList', int(keyid))
        entity = self.client.get(key)

        if not entity:
            # If the entity doesn't exist, return False
            return False
        print(int(Gold), Gold)
        entity['Gold'] = max(entity['Gold']+int(Gold), 0)
        # Save the updated entity back to Datastore
        self.client.put(entity)
        return True