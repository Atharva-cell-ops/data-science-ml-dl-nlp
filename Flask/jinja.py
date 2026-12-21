from flask import Flask, render_template, request
''' 
It created an instance of the Flask class,
which will be your WSGI(Web Server gateway Interface) application.
'''
app = Flask(__name__) ## WSGI application - Create an instance of the flask class

@app.route("/")
def welcome():
    return "<html><H1> Welcome to the Flask Page </H1></html>"

@app.route("/index", methods = ['GET'])
def index():
    return render_template('index.html')

@app.route("/about")
def about():
    return render_template("about.html")

@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        return f"Hello {name}"
    return render_template('form.html')

# Variable rule
@app.route('/success/<int:score>')
def success(score):
    res = " "
    if score >= 50:
        res = "Pass"
    else:
        res = "Fail"
    
    exp = {'score':score, 'res': res}
    return render_template('result.html', result = res)

if __name__ == "__main__":
    app.run(debug=True)
    