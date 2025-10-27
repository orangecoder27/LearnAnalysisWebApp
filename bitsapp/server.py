from flask import Flask, render_template, request, send_file
#EXTRA FROM VIDEO START
import io
import base64
from matplotlib.backends.backend_agg import FigureCanvasAgg as FigureCanvas
import matplotlib.pyplot as plt
import csv
#EXTRA FROM VIDEO END
from weather import get_current_weather
from waitress import serve
app = Flask(__name__)

@app.route('/')
@app.route('/home')
def home():
    return render_template("home.html")

@app.route('/stats')
def stats():
    with open('static/data/lebron.csv', mode='r') as file:
        reader = csv.DictReader(file)
        rows = [row for row in reader]
    return render_template('stats.html', rows=rows)

@app.route('/index')
def index():
    return render_template("index.html")

@app.route('/learnhome')
def learnhome():
    return render_template("learnhome.html")

@app.route('/central_basket')
def central_basket():
    with open('static/data/lebron.csv', mode='r') as file:
        reader = csv.DictReader(file)
        rows = [row for row in reader]
    return render_template('central_basket.html', rows=rows[-7:-2])

@app.route('/central_health')
def central_health():
    with open('static/data/lebron.csv', mode='r') as file:
        reader = csv.DictReader(file)
        rows = [row for row in reader]
    return render_template('central_health.html', rows=rows[-7:-2])

@app.route("/weather")
def get_weather():
    city=request.args.get("city")
    if not bool(city.strip()):
        city='Mysore'
    weather_data=get_current_weather(city)
    if not weather_data['cod']==200:
        return render_template("city-not-found.html")
    return render_template(
        "weather.html",
        title=weather_data["name"],
        status=weather_data["weather"][0]["description"].capitalize(),
        temp=f"{weather_data['main']['temp']:.1f}",
        feels_like=f"{weather_data['main']['feels_like']:.1f}"                                     
    )


@app.route("/scatter_data")
def scatter_data():
    return render_template("scatter_data.html")


@app.route('/scatterplot')
def scatterplot():
    x1=request.args.get("x1")
    x2=request.args.get("x2")
    x3=request.args.get("x3")
    x4=request.args.get("x4")
    x5=request.args.get("x5")
    y1=request.args.get("y1")
    y2=request.args.get("y2")
    y3=request.args.get("y3")
    y4=request.args.get("y4")
    y5=request.args.get("y5")
    print(x1)
    X=[int(x1), int(x2), int(x3), int(x4), int(x5)]
    Y=[int(y1), int(y2), int(y3), int(y4), int(y5)]
    plt.scatter(X, Y)
    fig=plt.gcf()
    canvas=FigureCanvas(fig)
    img_bytes = io.BytesIO()
    fig.savefig(img_bytes, format='png')
    img_bytes.seek(0) 
    img_base64 = base64.b64encode(img_bytes.getvalue()).decode('utf-8')
    plt.close(fig)
    return render_template('scatter.html', plot_data=img_base64)

@app.route('/barchart')
def barchart():
    x1=request.args.get("x1")
    x2=request.args.get("x2")
    x3=request.args.get("x3")
    x4=request.args.get("x4")
    x5=request.args.get("x5")
    y1=request.args.get("y1")
    y2=request.args.get("y2")
    y3=request.args.get("y3")
    y4=request.args.get("y4")
    y5=request.args.get("y5")
    print(x1)
    X=[str(x1), str(x2), str(x3), str(x4), str(x5)]
    Y=[int(y1), int(y2), int(y3), int(y4), int(y5)]
    plt.bar(X, Y)
    fig=plt.gcf()
    canvas=FigureCanvas(fig)
    img_bytes = io.BytesIO()
    fig.savefig(img_bytes, format='png')
    img_bytes.seek(0) 
    img_base64 = base64.b64encode(img_bytes.getvalue()).decode('utf-8')
    plt.close(fig)
    return render_template('bar.html', plot_data=img_base64)

@app.route("/bar_data")
def bar_data():
    return render_template("bar_data.html")

@app.route("/pie_data")
def pie_data():
    return render_template("pie_data.html")

@app.route('/piechart')
def piechart():
    x1=request.args.get("x1")
    x2=request.args.get("x2")
    x3=request.args.get("x3")
    x4=request.args.get("x4")
    x5=request.args.get("x5")
    y1=request.args.get("y1")
    y2=request.args.get("y2")
    y3=request.args.get("y3")
    y4=request.args.get("y4")
    y5=request.args.get("y5")
    print(x1)
    X=[str(x1), str(x2), str(x3), str(x4), str(x5)]
    Y=[int(y1), int(y2), int(y3), int(y4), int(y5)]
    plt.pie(Y, labels=X, autopct='%1.1f%%')
    plt.axis('equal')
    fig=plt.gcf()
    canvas=FigureCanvas(fig)
    img_bytes = io.BytesIO()
    fig.savefig(img_bytes, format='png')
    img_bytes.seek(0) 
    img_base64 = base64.b64encode(img_bytes.getvalue()).decode('utf-8')
    plt.close(fig)
    return render_template('pie.html', plot_data=img_base64)

@app.route("/line_data")
def line_data():
    return render_template("line_data.html")

@app.route('/linegraph')
def linegraph():
    x1=request.args.get("x1")
    x2=request.args.get("x2")
    x3=request.args.get("x3")
    x4=request.args.get("x4")
    x5=request.args.get("x5")
    y1=request.args.get("y1")
    y2=request.args.get("y2")
    y3=request.args.get("y3")
    y4=request.args.get("y4")
    y5=request.args.get("y5")
    print(x1)
    X=[str(x1), str(x2), str(x3), str(x4), str(x5)]
    Y=[int(y1), int(y2), int(y3), int(y4), int(y5)]
    plt.plot(X, Y, 'r-')
    fig=plt.gcf()
    canvas=FigureCanvas(fig)
    img_bytes = io.BytesIO()
    fig.savefig(img_bytes, format='png')
    img_bytes.seek(0) 
    img_base64 = base64.b64encode(img_bytes.getvalue()).decode('utf-8')
    plt.close(fig)
    return render_template('line.html', plot_data=img_base64)

@app.route("/regression_data")
def regression_data():
    return render_template("regression_data.html")

@app.route('/regressiongraph')
def regressiongraph():
    x1=request.args.get("x1")
    x2=request.args.get("x2")
    x3=request.args.get("x3")
    x4=request.args.get("x4")
    x5=request.args.get("x5")
    x6=request.args.get("x6")
    x7=request.args.get("x7")
    x8=request.args.get("x8")
    y1=request.args.get("y1")
    y2=request.args.get("y2")
    y3=request.args.get("y3")
    y4=request.args.get("y4")
    y5=request.args.get("y5")
    y6=request.args.get("y6")
    y7=request.args.get("y7")
    y8=request.args.get("y8")
    print(x1)
    import numpy as np
    X=[int(x1), int(x2), int(x3), int(x4), int(x5), int(x6), int(x7)]
    Y=[int(y1), int(y2), int(y3), int(y4), int(y5), int(y6), int(y7)]
    X=np.array(X).reshape(7, 1)
    Y=np.array(Y).reshape((7,))
    print(X)
    print(Y)
    from sklearn.linear_model import LinearRegression
    linreg=LinearRegression().fit(X, Y)
    plt.scatter(X, Y, marker='o', s=50, alpha=0.8)
    #print(int(linreg.coef_))
    #print(linreg.intercept_)
    plt.plot(X, linreg.coef_*X + linreg.intercept_, 'r-')
    plt.title("Least Squares Linear Regression")
    plt.scatter(float(x8), float(linreg.coef_)*float(x8) + linreg.intercept_, c="red", label="Your Point Predicted")
    plt.xlabel("Feature value (x)")
    plt.ylabel("Target value (y)")
    plt.legend()
    fig=plt.gcf()
    canvas=FigureCanvas(fig)
    img_bytes = io.BytesIO()
    fig.savefig(img_bytes, format='png')
    img_bytes.seek(0) 
    img_base64 = base64.b64encode(img_bytes.getvalue()).decode('utf-8')
    plt.close(fig)
    return render_template('regression.html', plot_data=img_base64)

@app.route("/classification_data")
def classification_data():
    return render_template("classification_data.html")

@app.route('/classificationgraph')
def classificationgraph():
    x1=request.args.get("x1")
    x2=request.args.get("x2")
    x3=request.args.get("x3")
    x4=request.args.get("x4")
    x5=request.args.get("x5")
    x6=request.args.get("x6")
    x7=request.args.get("x7")
    x8=request.args.get("x8")
    x9=request.args.get("x9")
    x10=request.args.get("x10")
    x11=request.args.get("x11")
    y1=request.args.get("y1")
    y2=request.args.get("y2")
    y3=request.args.get("y3")
    y4=request.args.get("y4")
    y5=request.args.get("y5")
    y6=request.args.get("y6")
    y7=request.args.get("y7")
    y8=request.args.get("y8")
    y9=request.args.get("y9")
    y10=request.args.get("y10")
    y11=request.args.get("y11")
    print(x1)
    X1=[int(x1), int(x2), int(x3), int(x4), int(x5)]
    Y1=[int(y1), int(y2), int(y3), int(y4), int(y5)]
    X2=[int(x6), int(x7), int(x8), int(x9), int(x10)]
    Y2=[int(y6), int(y7), int(y8), int(y9), int(y10)]
    X3=[[int(x11)]]
    Y3=[[int(y11)]]
    plt.scatter(X1, Y1, marker='o', c="red", alpha=0.7, label="Class 1")
    plt.scatter(X2, Y2, marker='o', c="green", alpha=0.7, label="Class 2")
    plt.scatter(X3, Y3, marker='x', c="blue", alpha=0.7, label="Your Point")
    import numpy as np
    X=np.array([[int(x1), int(y1)],[int(x2), int(y2)],[int(x3), int(y3)],[int(x4), int(y4)],[int(x5), int(y5)],
                [int(x6), int(y6)],[int(x7), int(y7)],[int(x8), int(y8)],[int(x9), int(y9)],[int(x10), int(y10)]])
    Y=[1,1,1,1,1,2,2,2,2,2]
    from sklearn.neighbors import KNeighborsClassifier
    classifier = KNeighborsClassifier(n_neighbors=3)
    classifier.fit(X, Y)
    pred=int(classifier.predict(np.array([int(x11), int(y11)]).reshape(1, -1))[0])
    plt.title("Classification")
    plt.xlabel("X")
    plt.ylabel("Y")
    plt.legend()
    fig=plt.gcf()
    canvas=FigureCanvas(fig)
    img_bytes = io.BytesIO()
    fig.savefig(img_bytes, format='png')
    img_bytes.seek(0) 
    img_base64 = base64.b64encode(img_bytes.getvalue()).decode('utf-8')
    plt.close(fig)
    return render_template('classification.html', plot_data=img_base64, prediction=pred)

if __name__=="__main__":
    serve(app, host="0.0.0.0", port=8000)