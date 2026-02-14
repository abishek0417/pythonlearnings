from flask import *
app=Flask('__name__')

@app.route('/')
def homepage():
    course=['c++','python','c','java','php']
    is_logged_in=False
    return render_template('home.html',course=course,is_logged_in=is_logged_in)

@app.route('/next')
def next():
    name='abishek'
    a=['apple','orange','grape','banana']
    #return render_template('next.html',a=a,name=name)


if __name__ ==('__main__'):
    app.run(debug=True)
