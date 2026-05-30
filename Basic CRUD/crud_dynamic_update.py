import pymysql

def testUpdate1():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "update user_data set name = 'Rehman Malik' where id =1"
    cursor.execute(sql)
    connection.commit()
    connection.close()
    print('data updated successfully')


def testUpdate2():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "update user_data set name = %s where id = %s"
    data = ('Ravi Ajad', 5)
    cursor.execute(sql, data)
    connection.commit()
    connection.close()
    print('data updated2 successfully')


def testUpdate3(name, id):
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "update user_data set name = %s where id = %s"
    data = (name, id)
    cursor.execute(sql, data)
    connection.commit()
    connection.close()
    print('data updated3 successfully')


def testInsert4(data):
    id = data['id']
    name = data['name']
    empid = data['emp_id']
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "update user_data set name= %s, emp_id= %s where id = %s"
    data = (name, empid, id)
    cursor.execute(sql, data)
    connection.commit()
    connection.close()
    print('data updated4 successfully')


testUpdate1()
testUpdate2()
testUpdate3('Aman', 3)
params = {}
params['id'] = 2
params['name'] = 'abc def'
params['emp_id'] = 6
testInsert4(params)