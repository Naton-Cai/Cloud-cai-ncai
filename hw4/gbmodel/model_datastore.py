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

from .Model import Model
from datetime import datetime
from google.cloud import datastore

def from_datastore(entity):
    """Translates Datastore results into the format expected by the
    application.

    Datastore typically returns:
        [Entity{key: (kind, id), prop: val, ...}]

    This returns:
        [ song, genre, performer, writer, date, lyrics, rating, url ]
    where song, genre, performer, writer, date, lyrics, rating, and url are Python strings
    """
    if not entity:
        return None
    if isinstance(entity, list):
        entity = entity.pop()
    return [entity['song'],entity['genre'],entity['performer'],entity['writer'],entity['date'],entity['lyrics'],entity['rating'],entity['url'], entity.key.id]


class model(Model):
    def __init__(self):
        self.client = datastore.Client('cloud-cai-ncai')

    def select(self):
        query = self.client.query(kind = 'Songlist')
        entities = list(map(from_datastore,query.fetch()))
        return entities

    #inserts a new entity
    def insert(self,song, genre, performer, writer, date, lyrics, rating, url):
        key = self.client.key('Songlist')
        rev = datastore.Entity(key)
        rev.update( {
            'song': song, 
            'genre': genre, 
            'performer': performer, 
            'writer': writer, 
            'date': date, 
            'lyrics': lyrics,   
            'rating': rating, 
            'url': url
            })
        self.client.put(rev)
        return True
    
    #deletes from the datastore based on the numerical id of the entity
    def delete(self, keyid):
        print(keyid)
        key = self.client.key('Songlist', int(keyid))
        self.client.delete(key)
