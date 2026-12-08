from flask import Flask, render_template, request

app = Flask(__name__)

@app.route('/')
def message():
    return "Welcome back, thanks for coming back to learn Building."

@app.route('/success/<int:score>')
def successres(score):
    if score >= 50:
        res = 'pass'
    else:
        res = 'fail'
        
    exp = {'score': score, 'res': res}
        
    return render_template('result.html', result=exp)
       

if __name__ == '__main__':
    app.run(debug=True)