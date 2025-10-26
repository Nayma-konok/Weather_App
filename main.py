from flask import Flask,render_template
import pandas as pd

app=Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/api/v1/<station>/<date>")
def about(station,date):
    # temperature=24
    # return{}
    filename="data_small\TG_STAID"+str(station).zfill(6)+".txt"
    df=pd.read_csv(filename, skiprows=20, parse_dates=["    DATE"])
    tempareture=df.loc[df['    DATE']==date]["   TG"].squeeze()/10
    # tempareture=df.station("data")
    return {"station":station,
            "date":date,
            "tempareture":tempareture}

if __name__=="__main__":
    app.run(debug=True) #by default flask use 5000 port,we could mention the port number