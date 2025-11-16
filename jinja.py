## building url dynamically
## jinja 2  template engine
## varable rule 

### jinja 2 template engine 
'''
{{}} => expression to prin output in html
{%...%} => conditional statements , for loops
{#..#} => this is for comments
'''


from flask import Flask , render_template , request , redirect , url_for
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




## variable rule
# @app.route('/success/<int:score>')
# def success(score):
#     return "The marks you got is " + str(score)


@app.route('/success/<int:score>')
def successres(score):
    res = ""
    if score>=50:
        res = "Passed"
    else:
        res = 'Failed'

    return render_template('result.html' , results = res)


@app.route('/successres/<int:score>')
def success(score):
    res = ""
    if score>=50:
        res = "Passed"
    else:
        res = 'Failed'

    exp = {'score':score , 'res':res}
    return render_template('result1.html' , results = exp)


## if condition 

@app.route('/successif/<int:score>')
def successif(score):
   res = ""

    
   return render_template('result.html' , results = score)  



@app.route('/fail/<int:score>')
def fail(score):
    return render_template('result.html', results=score)


@app.route('/submits', methods=["POST", "GET"])
def submits():
    if request.method == 'POST':
        science = float(request.form['science'])
        maths = float(request.form['maths'])
        c = float(request.form['c'])
        data_science = float(request.form['data_science'])

        total_score = (science + maths + c + data_science) / 4

        return redirect(url_for('success', score=int(total_score)))

    return render_template('getresult.html')




if __name__  == "__main__":
    app.run(debug = True)
