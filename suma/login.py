import re

from flask import *
app=Flask(__name__)

@app.route('/')
def home():
    return render_template('home.html')

@app.route('/result2' ,methods=['POST','GET'])
def result1():
    if request.method=='POST':
        a=request.form['username']
        b=request.form['password']
        return render_template('result.html',a=a,b=b)
if __name__=='__main__':
    app.run(debug=True,port=5000)