"""
A simple song flask web app.
"""
import flask
from flask.views import MethodView
from home import Home
from index import Index
from submit import Submit

app = flask.Flask(__name__)

app.add_url_rule('/',
                 view_func=Home.as_view('home'),
                 methods=['GET'])

app.add_url_rule('/index',
                 view_func=Index.as_view('index'),
                 methods=['GET', 'POST'])

app.add_url_rule('/submit',
                 view_func=Submit.as_view('submit'),
                 methods=['GET', 'POST'])

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
