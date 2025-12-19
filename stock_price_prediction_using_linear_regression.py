# stock price production using linear regression
import pandas as pd
import numpy as np
from sklearn import preprocessing
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
def prepare_date(df, forecast_col, forecast_out, test_size):
    label = df[forecast_col].shift(-forecast_out) #create new column with 5 rows are NaN
    X = np.array(df[[forecast_col]]) #feature array
    X = preprocessing.scale(X) #processing feature array
    X_lately = X[:-forecast_out] #create column i want to use later in prediction
    X = X[:-forecast_out] #X that will have training and testing data
    label.dropna(inplace=True) #droopping NaN values
    y = np.array(label) #assigning y
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=test_size, random_state=0) #cross validation
    response = [X_train, X_test, y_train, y_test, X_lately]
    return response
df = pd.read_csv('stock_prices.csv') #load data
df = df[df.symbol == "GOOG"] #filter data for specific stock symbol
forecast_col = "close" #column to forecast
forecast_out = 5 #number of days to forecast
test_size = 0.2 #size of test data
X_train, X_test, y_train, y_test, X_lately = prepare_date(df, forecast_col, forecast_out, test_size)
learner = LinearRegression() #create linear regression model
learner.fit(X_train, y_train) #train the model
accuracy = learner.score(X_test, y_test) #test the model
print("Model accuracy:",accuracy)
forecast = learner.predict(X_lately) #make prediction
response = {} #creating json object
response['test_score'] = accuracy
response['forecast_set']=forecast
print(response)