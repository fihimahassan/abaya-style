from flask import Flask,render_template,request

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def chack_role():
    massage=''
    if request.methed=='POST':
        role = request.form['role'].strip().lower()
    
        #Conditional statements to determine access 
        if role == 'admin':
            massage = "Access granted. you have full adminstrative privileges"
        elif role =='editor':
            massage='Access granted. you can edit content but can not change setting.'
        elif role== 'viewer':
            massage= 'Access grandted. you can view contact but cannot make change.'
        else:
            massage = 'Access denied. Unknown role. please contact the adminstrator.'
            
    return render_template('index.html', message=massage)
if __name__ == '__main__':
        app.run(debug=True)