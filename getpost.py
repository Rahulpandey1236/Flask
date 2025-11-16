from flask import Flask , render_template , request
'''
it cretaes an instance of flask app
which will be your WSGI (web server gateway interface ) application
'''

## WSGI application
app = Flask(__name__)

## this is decorator
@app.route("/") # whenever i hit  this / with my URL it will call my welcome fuction
def welcome():
    return "<html><h1>welcome to the falsk course </h1></html>"


@app.route("/index" , methods = ['GET']) 
def index():
    return render_template('index.html')

@app.route("/about") 
def about():
    return render_template('about.html')

@app.route('/form' , methods = ['GET' , 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name']
        return f'hello {name}!'
    return render_template('form.html')


@app.route('/submit' , methods = ['GET' , 'POST'])
def submit():
    if request.method == 'POST':
        name = request.form['name']
        return f'hello {name}!'
    return render_template('form.html')

if __name__  == "__main__":
    app.run(debug = True)
