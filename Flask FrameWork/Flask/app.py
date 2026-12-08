from flask import Flask

#* To run this page
# cd "Flask FrameWork\Flask"                                                    
# py fileName.py

app = Flask(__name__)

@app.route("/")
def welcome():
    return "<html><h1>Welcome to Flask - HTML integration  Lecture</h1></html>"

@app.route("/index")
def indexPage():
    return "Welcome to index page"

if __name__ =="__main__":
    app.run()