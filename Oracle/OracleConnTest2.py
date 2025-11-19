# py program for demonstrating how to get Connection from Oracle DatabaseSTEP-1
import oracledb  #o is alias name to oracledb
#STEP-2
#varname=oracledb.connection("Connection URL")
#Connection Url="username/password@DNS/ServiceID"
connection=oracledb.connect("")
#<class 'oracledb.Connection'>
