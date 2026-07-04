from sklearn.linear_model import LinearRegression
import pandas as pd
import pickle
df = pd.read_csv("Bikedataset.csv")

df["Seasons"] = df["Seasons"].map({
    'Winter': 1,
    'Summer': 2,
    'Autumn': 3,
    'Spring': 4
})

df["Holiday"] = df["Holiday"].map({
    'Holiday': 1,
    'No Holiday': 0
})

df["Functioning Day"] = df["Functioning Day"].map({
    'Yes':1,
    'No':0
})

#print(df.head())

X = df[["Hour","Temperature(C)","Humidity(%)","Wind speed (m/s)","Visibility (10m)","Dew point temperature(C)","Solar Radiation (MJ/m2)","Rainfall(mm)","Snowfall (cm)","Seasons","Holiday","Functioning Day"]]
y = df["Rented Bike Count"]

model = LinearRegression()
model.fit(X,y)

#rented_bikes = model.predict([[0,-5.2,37,2.2,2000,-17.6,0,0,0,1,0,1]])
#print(rented_bikes)

fh = open("Bikedataset.pkl","wb")
pickle.dump(model,fh)
fh.close()