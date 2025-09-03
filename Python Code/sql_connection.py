from fileinput import close
import pandas as pd
import mysql.connector

#Connection to SQL Server
cnn = mysql.connector.connect(
    host='localhost',
    user='Tanishq',
    password='12345',
    database='banking'
)
query = "select * from customer"
df = pd.read_sql(query, cnn)
cnn.close()