from flask import Flask, request, render_template
import pickle

app = Flask(__name__)
model = pickle.load(open("Bikedataset.pkl","rb"))


@app.route('/', methods=['GET', 'POST'])
def bike():
    if request.method == 'GET':
        return render_template("bike.html")
    elif request.method == 'POST':
        a = int(request.form['hours'])
        b = float(request.form['temperature'])
        c = int(request.form['humidity'])
        d = float(request.form['wind'])
        e = int(request.form['visibility'])
        f = float(request.form['dewpoint'])
        g = float(request.form['radiation'])
        h = float(request.form['rainfall'])
        i = float(request.form['snowfall'])
        j = int(request.form['seasons'])
        k = int(request.form['holiday'])
        l = int(request.form['functioning'])
        rent_bike = model.predict([[a,b,c,d,e,f,g,h,i,j,k,l]])
        bike_arr = round(rent_bike[0],2)
        return render_template("bike.html", bike_arr=bike_arr)

if __name__ == '__main__':
    app.run(debug=True)