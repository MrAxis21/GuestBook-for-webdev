from flask import Flask, render_template, request, session, redirect
from datetime import datetime
app=Flask(__name__)
app.secret_key = "dev-secret"
@app.route("/sign", methods=["GET","POST"])
def sign():
    if request.method == "POST":
        name = request.form["name"]
        entry = {"name": name, "time": datetime.now().strftime("%H:%M:%S")}
        guestbook = session.get("guestbook", [])
        guestbook.insert(0, entry) 
        session["guestbook"] = guestbook
        return redirect("/guestbook")
    return render_template("sign.html")


@app.route("/")
def homepage():
    return render_template("base.html")

@app.route("/guestbook")
def guestbook():
    return render_template("guestbook.html")



@app.route("/clear", methods=["POST"])
def clear():
    session["guestbook"]=[]
    return redirect("/")

if __name__ =="__main__":
    app.run(debug=True)

