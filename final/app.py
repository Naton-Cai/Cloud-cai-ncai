"""
A Store Manager for D&D 5e
"""
import flask
from flask.views import MethodView
from home import Home
from new_store import New_store
from update_store import Update_store
#from index import Index
#from submit import Submit

app = flask.Flask(__name__)

app.add_url_rule('/',
                 view_func=Home.as_view('home'),
                 methods=['GET', 'POST'])

app.add_url_rule('/new_store',
                 view_func=New_store.as_view('new_store'),
                 methods=['GET', 'POST'])

app.add_url_rule('/update',
                 view_func=Update_store.as_view('update_store'),
                 methods=['GET', 'POST'])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
