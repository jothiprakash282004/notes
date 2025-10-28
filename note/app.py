from flask import Flask,render_template
app=Flask(__name__)
@app.route("/")
@app.route('/main')
def mainpage():
    return render_template('tasks.html')

@app.route('/tasks')
def taskpage():   
    return render_template('table.html')

if __name__=='__main__':
    app.run(debug=True)