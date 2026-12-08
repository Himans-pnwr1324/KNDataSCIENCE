from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/')
def message():
    return "Welcome back, thanks for coming back to learn get and post method"

@app.route('/index', methods = ['GET'])
def index():
    return render_template('index1.html')

#??  Post method
@app.route('/form', methods = ['GET', 'POST'])
def form():
    if request.method == 'POST':
        name = request.form['name'] # name is id in html form label where id = 'name'
        return f"hello {name}!"
    
    #?? else Retrun
    return render_template('form.html')

if __name__ =="__main__":
    app.run(debug=True)