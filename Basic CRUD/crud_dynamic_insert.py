import pymysql

def testinsert():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "INSERT INTO user_data VALUES (6,'Anjali Yadav', 2)"
    cursor.execute(sql)
    connection.commit()
    connection.close()
    print("Data Inserted Successfully")

def testinsert2():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "INSERT INTO user_data VALUES (%s, %s, %s)"
    data=(7,'Bubby Malviya',5)
    cursor.execute(sql,data)
    connection.commit()
    connection.close()
    print("Data Inserted2 Successfully")

def testInsert3(id, name, emp_id):
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "insert into user_data values(%s, %s, %s)"
    data = (id, name, emp_id)
    cursor.execute(sql, data)
    connection.commit()
    connection.close()
    print('data inserted3 successfully')

def testInsert4(data={}):
    id = data['id']
    name = data['name']
    empid = data['emp_id']
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "insert into user_data values(%s, %s, %s)"
    data = (id, name, empid)
    cursor.execute(sql, data)
    connection.commit()
    connection.close()
    print('data inserted4 successfully')




testinsert()
testinsert2()
testInsert3(8,'Ravi Kumar',6)
testInsert4({'id':9,
             'name':'Aman Singh',
             'emp_id':4})