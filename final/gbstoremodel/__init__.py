from .Store_model_datastore import StoreModel
from .Item_model_datastore import ItemModel

AppStoreModel = StoreModel()
AppItemModel = ItemModel()

def get_store_model():
    return AppStoreModel

def get_item_model():
    return AppItemModel