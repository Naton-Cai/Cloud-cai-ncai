model_backend = 'sqlite3'

if model_backend == 'sqlite3':
    from .model_datastore import model
else:
    raise ValueError("No appropriate databackend configured. ")

appmodel = model()

def get_model():
    return appmodel