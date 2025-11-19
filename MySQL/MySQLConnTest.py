# this prog demonstrates how to get connection from mysql

import mysql.connector
con=mysql.connector.connect(host="localhost",
                            user="root",
                            passwd="root")
print("Python program got connection from mysql")
