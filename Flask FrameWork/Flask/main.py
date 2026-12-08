# Ingegration of HTML - flask web app
#* To run this page
# cd "Flask FrameWork\Flask"                                                    
# py fileName.py

from flask import Flask, render_template

app = Flask(__name__)

#@app.route("/") --->>>. decorator
#def welcome(): #?? below is bad practise so make another page of html and redirect it 
   #??  return "<html><h1>Welcome to Flask - HTML integration  Lecture</h1></html>"

@app.route("/render")
def htmlpage():
    return render_template("index1.html")

@app.route('/about')
def about():
    return render_template('about.html')

if __name__ =="__main__":
    app.run(debug = True)