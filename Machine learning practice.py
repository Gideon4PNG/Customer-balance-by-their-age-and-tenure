import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error

def main(): 

    file=pd.read_excel("C:\\Users\\DTS-Loaner#209\\Desktop\\Kaggle Data Sets\\customer_churn_data.csv.xlsx")
    
    #print(file.head())
    #print(file.info())
   # print(file.head())
    #print(file["Age"])
   # print(file["Age"].mean())
   # age_mean=file["Age"].mean()
    #print(f"the mean of the age column is {age_mean}")

    #Lets us use the age and tenure columns to predict the Balance column


    #First thing first, lets us keep the releveant coulmns we want to wrok on




    file=file[["Age","Tenure","Balance"]]

    print(file.head())


    #Buildin the actual model
    x=file[["Age","Tenure"]]
    y=file["Balance"]


    x_train, x_test, y_train, y_test=train_test_split(x,y,test_size=0.2,random_state=42)

    model=LinearRegression()
    model.fit(x_train,y_train)

    y_pred=model.predict(x_test)

    mse=mean_squared_error(y_test,y_pred)
    print(f"The mean squarred error of the model is: {mse}")

    #Predicting the balance of a new customer with age 30 and tenure of 5 years
    new_customer=[[30,5]]
    predict_balance=model.predict(new_customer)
    print(f"The predicted value of the customer aged 30 with a tenure of 5 years is:{predict_balance}")


main()