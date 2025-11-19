# py program for demonstrating how to get Connection from Oracle Database
#varname=oracledb.connection("Connection URL")
#Connection Url="username/password@DNS/ServiceID"
import oracledb
connection=oracledb.connect("username/password@DNS/ServiceId")

#<class 'oracledb.Connection'>
