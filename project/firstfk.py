from flask import *
app=Flask(__name__)

@app.route('/')
def homepage():
    return render_template('homepage.html')
@app.route('/hello',methods=['GET'])
def helo():
    return "hello world\n",202
@app.route('/confrm',methods=['POST','GET'])
def nextpage():
    if request.method=='POST':
        n=request.form.get('name')
        a=request.form.get('age')
    return render_template('confirmpage.html',n=n,a=a)

@app.route('/handle_url')
def handle():
    if 'greeting' in request.args.keys() and 'name' in request.args.keys():
        greet = request.args['greeting']
        name = request.args['name']
        return f"{greet} {name}"
    else:
        return "not"


if __name__ == ('__main__'):
    app.run(debug=True,port=1400)