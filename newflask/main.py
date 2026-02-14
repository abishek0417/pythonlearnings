from flask import *
from curd_operation import *
app =Flask(__name__)
@app.route('/')
@app.route('/home')
def openhomepage():
    return render_template('home.html')

@app.route('/addstudent')
def openstudentregisteration():
    return render_template('studentR.html')

@app.route('/savetostdtable',methods=['POST','GET'])
def insertstd():
    if request.method=='POST':
        try:
            sn=request.form['sname']
            m1=request.form['mark1']
            m2 = request.form['mark2']
            m3 = request.form['mark3']
            dept=request.form['dept']
            stlocation=request.form['Location']
            stgender=request.form['gender']
            stdob = request.form['sdate']
            stphone=request.form['sphone']
            msg=studentinsert(sn,m1,m2,m3,dept,stlocation,stgender,stphone,stdob)
        except:
            msg="Not Inserted"
        finally:
            return render_template('result.html',msg=msg)

@app.route('/addhod')
def openhodregisteration():
    return render_template('HOD.html')
@app.route('/savetohod',methods=['POST','GET'])
def inserthod():
    if request.method=='POST':
        try:
            hodname=request.form['hodname']
            hodphno=request.form['hodphno']
            msg=hodinsert(hodname,hodphno)
        except:
            return "Not inserted"
        finally:
            return render_template("/result.html",msg=msg)
@app.route('/adddept')
def opendeptregisteration():
    return render_template('DR.html')
@app.route('/savetodept',methods=['POST','GET'])
def insertdept():
    if request.method=='POST':
        try:
            dname=request.form['dname']
            did=request.form['did']
            msg=deptinsert(dname,did)
        except:
            msg="not inserted"
        finally:
            return render_template('/result.html',msg=msg)

@app.route('/viewstudent',methods=['GET'])
def viewstud():
    rows=studentdetails()
    print(rows)
    return render_template('views.html',rows=rows)

@app.route('/viewhod')
def viewhod():
    rows = hoddetails()
    print(rows)
    return render_template('viewhod.html', rows=rows)

@app.route('/viewdepartment')
def viewdept():
    rows = departmentdetails()
    print(rows)
    return render_template('viewdept.html', rows=rows)

@app.route('/<id>/sdelete')
def studentdelete(id):
    print(id)
    msg = studentsingledelete(id)
    return render_template("result.html",msg = msg)

@app.route('/<id>/sedit')
def studentedit(id):
    print(id)
    available_options=['TamilNadu','Andra','Kerala','Mumbai']
    gender_opt=['FEMALE','MALE']
    rows = studentsingledetails(id)
    print(rows)
    selected_value=rows[0][6]
    gender_value=rows[0][7]
    return render_template("update_student.html",rows = rows,available_options=available_options,selected_value=selected_value,gender_opt=gender_opt,gender_value=gender_value)


@app.route('/updatestudenttodb',methods=['POST','GET'])
def studentup():
    if request.method=='POST':
        i=request.form["sid"]
        sn=request.form["sname"]
        sm1=request.form["sm1"]
        sm2=request.form["sm2"]
        sm3=request.form["sm3"]
        sd=request.form["dname"]
        sl=request.form["locations"]
        sg=request.form["gender"]
        sp=request.form["sphone"]
        sdo=request.form["sdob"]
        print(sn,sm1,sm2,sm3,sd,sl,sg,sp,sdo)
        msg=studentupdate(i,sn,sm1,sm2,sm3,sd,sl,sg,sp,sdo)
        return render_template("result.html",msg=msg)

@app.route('/<id>/hoddelete')
def hoddelete(id):
    msg=hodsingledelete(id)
    return render_template('result.html',msg=msg)

@app.route('/<id>/hodedit')
def hodedit(id):
    rows=hodsingledetails(id)
    print(rows)
    return render_template('update_hod.html',rows=rows)

@app.route('/updatehod',methods=['POST','GET'])
def updatehod():
    if request.method=="POST":
        id=request.form['id']
        hodname=request.form['hodname']
        hodphno = request.form['hodphno']
        msg=hodupdate(id,hodname,hodphno)
    return render_template('result.html',msg=msg)

@app.route('/<id>/dedit')
def dedit(id):
    rows=departmentsingledetails(id)
    return render_template('update_dept.html',rows=rows)

@app.route('/<id>/ddelete')
def ddelete(id):
    msg=departmentsingledelete(id)
    return render_template('result.html',msg=msg)

@app.route('/updept',methods=['POST','GET'])
def updatedepartment():
    if request.method=='POST':
        deptid=request.form['deptid']
        dname=request.form['dname']
        did=request.form['did']
        msg=departmentupdate(deptid,dname,did)
        return render_template('result.html',msg=msg)

if __name__=='__main__':
    app.run(debug=True,port=1812)