

from flask import Flask, request,render_template, redirect,url_for, session
import json
import os 




app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")

with open("questions.json","r",encoding="utf-8") as f:
    questions = json.load(f)

with open("fin.json","r",encoding="utf-8") as f:
    resultat_json = json.load(f)


@app.route('/',methods=['GET','POST'])
def home():

    if "step" not in session:
        session["step"] = 0
        session["points"] = {"A" : 0, "B" : 0, "C" : 0, "D" : 0}

    if request.method == "POST":
        answer = request.form.get("answer")
        session["points"][answer] += 1
        session["step"] += 1
    
    step = session["step"]


    if step >= len(questions):
        points = session["points"]
        mxim = max(points, key= points.get)
        result=resultat_json[mxim]
        return render_template("fin.html", points=points,title= result["title"], description=result["description"])    
    
    return render_template("questionnaire.html",
                           question = questions[step],
                           step = step + 1,
                           total = len(questions),

                           )

@app.route('/reset')
def restart():
    session.clear()
    return(redirect(url_for('home')))
    

if __name__ == '__main__':

  
    app.run(debug=True)
