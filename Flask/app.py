from flask import Flask 
''' 
It created an instance of the Flask class,
which will be your WSGI(Web Server gateway Interface) application.
'''
app = Flask(__name__) ## WSGI application - Create an instance of the flask class

@app.route("/")
def welcome():
    return f"Welcome to this {app} course"

@app.route("/index")
def index():
    return "welcome to index page"

if __name__ == "__main__":
    app.run(debug=True)
    

