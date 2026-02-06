import flask
from distancia import Punto

app = flask.Flask(__name__)
app.secret_key = "secret"  # required for flash

@app.route("/")
def main():
    return flask.render_template("index.html")

@app.route("/distance")
def distance():
    return flask.render_template("distance.html")

@app.route("/distance/get_result")
def get_result(): #using query string 
    print(flask.request.args) 
    x_1=flask.request.args.get("x_1")
    y_1=flask.request.args.get("y_1")
    x_2=flask.request.args.get("x_2")
    y_2=flask.request.args.get("y_2")
    p1=Punto(x_1,y_1)
    p2=Punto(x_2,y_2)
    if p1==p2:
        flask.flash("The two points are the same. Distance is zero.")#attach message to the next request
        return flask.redirect(flask.url_for("distance"))
    distancia=p1.distancia(p2)
    img = p1.graph_distance(p2)

    return flask.render_template(
        "result.html",  
        result=distancia,
        img=img
    )
        
if __name__ == '__main__':
    app.add_url_rule("/distance/get_result",view_func=get_result) #http://127.0.0.1:5000/distance/get_result?x_1=2&x_2=3&y_1=5&y_2=6
    app.run(debug=True)