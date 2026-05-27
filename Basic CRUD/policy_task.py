import pymysql

connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', db='testpython')
cursor = connection.cursor()
sql = "Create table IF NOT EXISTS Policy (policy_id int primary key, policy_name VARCHAR(100), policy_amount DECIMAL(10,2),start_date DATE)"
cursor.execute(sql)
print("Table create Successfully")
insert = "INSERT INTO Policy VALUES (7, 'Max Life terms', 3114.44, '2012-03-21')"
cursor.execute(insert)
print("Data insert successfully")
update = "Update policy set policy_name = 'HDFC Health' where policy_id = 2"
cursor.execute(update)
print("Data update successfully")
delete ="delete from Policy where policy_id = 2"
cursor.execute(delete)
print("Data delete successfully")
connection.commit()
connection.close()
