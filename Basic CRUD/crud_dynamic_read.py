import pymysql


def testread1():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "select * from user_data"
    cursor.execute(sql)
    data = cursor.fetchall()
    for row in data:
        print(row)
    connection.commit()
    connection.close()

    print("data Read Successfully")


def testread2():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "select * from user_data"
    cursor.execute(sql)
    data = cursor.fetchall()
    columnName = ('id', 'name', 'emp_id')
    for x in data:
        print(x)
        # print({columnName[i]: x[i] for i, _ in enumerate(x)})
    connection.commit()
    connection.close()


def testRead3():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()

    sql = "select * from user_data"
    # sql = "select * from user where id = 1"
    # sql = "select * from user where LastName = 'Kumar'"
    # sql = "select * from user where name like 'a%'"
    # sql = "select * from user where Salary = 50000"

    print('sql => ', sql)
    cursor.execute(sql)
    result = cursor.fetchall()
    for data in result:
        print(data[0], '\t', data[1], '\t', data[2])
    connection.commit()
    connection.close()


def testRead4(id, name, emp_id):
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()

    sql = 'select * from user_data'
    if id != 0:
        sql += " where id = " + str(id)
    if name != '':
        sql += " and name like '" + name + "%'"
    if emp_id != 0:
        sql += " and emp_id = " + str(emp_id)

    print('sql => ', sql)
    cursor.execute(sql)
    result = cursor.fetchall()
    for data in result:
        print(data[0], '\t', data[1], '\t', data[2])

    connection.commit()
    connection.close()


def testRead5(param={}):
    id = param.get('id', 0)
    name = param.get('name', '')
    empid = param.get('emp_id', 0)

    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()
    sql = "select * from user_data where 1=1"
    if id != 0:
        sql += " and id = " + str(id)
    if name != '':
        sql += " and name like '" + name + "%'"
    if empid != 0:
        sql += " and emp_id = " + str(empid)
    print('sql => ', sql)
    cursor.execute(sql)
    result = cursor.fetchall()
    for data in result:
        print(data[0], '\t', data[1], '\t', data[2])
    connection.commit()
    connection.close()

def testRead6(param={}):
    id = param.get('id', 0)
    name = param.get('name', '')
    empid = param.get('emp_id', 0)
    pageNo = param.get('pageNo', 0)
    pageSize = param.get('pageSize', 0)

    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='testpython')
    cursor = connection.cursor()

    sql = "SELECT * FROM user_data WHERE 1=1"
    if id != 0:
        sql += " AND id = " + str(id)
    if name != '':
        sql += " AND name LIKE '" + name + "%'"
    if empid != 0:
        sql += " AND emp_id = " + str(empid)

    # Pagination
    if pageSize > 0:
        offset = (pageNo - 1) * pageSize
        sql += " LIMIT " + str(offset) + ", " + str(pageSize)

    print('sql =>', sql)

    cursor.execute(sql)
    result = cursor.fetchall()
    for data in result:
        print(data[0], '\t', data[1], '\t', data[2])

    connection.commit()
    connection.close()


testread1()
testread2()
testRead3()
testRead4(4, 'Anita',  4)
testRead5({'name': ''})

param = {'id': 4,
         'name': 'Aman',
         'emp_id': 1,
         'pageNo': 1,
         'pageSize': 2
         }
#testRead5(param)
testRead6(param)