import pymysql

connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', db='testpython')
cursor = connection.cursor()
sql = "DELETE FROM user_data WHERE ID =6"
cursor.execute(sql)
connection.commit()
connection.close()
print("Data Delete Successfully")