import pymysql

connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', db='testpython')
cursor = connection.cursor()
sql = "update user_data set name = 'Ramesh Verma' where id =6"
cursor.execute(sql)
connection.commit()
connection.close()
print("data Update Successfully")
