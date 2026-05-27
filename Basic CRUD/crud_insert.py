import pymysql

connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', db='testpython')
cursor = connection.cursor()
sql = "INSERT INTO user_data VALUES (5,'Niharika Aurora', 2)"
cursor.execute(sql)
connection.commit()
connection.close()
print("Data Inserted Successfully")