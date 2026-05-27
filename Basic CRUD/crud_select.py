import pymysql

connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', db='testpython')
cursor = connection.cursor()
sql = "select * from user_data"
cursor.execute(sql)
result = cursor.fetchall()
print(result)
connection.commit()
connection.close()  