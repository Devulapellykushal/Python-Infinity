# Program for demonstrating how to create cursor object
import oracledb as orc
con=orc.connect("username/password/@localhost/serviceid")
print("Type of con:{}".format(con))
# connect con to cursor by using cursor()
