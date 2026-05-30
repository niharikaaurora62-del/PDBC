import pymysql

def testUpdate1():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
    cursor = connection.cursor()
    sql = "update CollegeSystem set studentname = 'Update1 function' where studentid =1"
    cursor.execute(sql)
    connection.commit()
    connection.close()
    print('data updated successfully')


def testUpdate2():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
    cursor = connection.cursor()
    sql = "update CollegeSystem set studentname = %s where studentid = %s"
    data = ('Update2 Test', 2)
    cursor.execute(sql, data)
    connection.commit()
    connection.close()
    print('data updated2 successfully')


def testUpdate3(studentname, studentid):
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
    cursor = connection.cursor()
    sql = "update CollegeSystem set studentname = %s where studentid = %s"
    data = (studentname, studentid)
    cursor.execute(sql, data)
    connection.commit()
    connection.close()
    print('data updated3 successfully')


def testUpdate4(data):
    studentid = data['studentid']
    studentname = data['studentname']
    branch = data['branch']
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
    cursor = connection.cursor()
    sql = "update CollegeSystem set studentname= %s, branch= %s where studentid = %s"
    data = (studentname, branch, studentid)
    cursor.execute(sql, data)
    connection.commit()
    connection.close()
    print('data updated4 successfully')


testUpdate1()
testUpdate2()
testUpdate3('Update3 Test', 3)
params = {}
params['studentid'] = 4
params['studentname'] = 'Update4 test'
params['branch'] = 'Update4'
testUpdate4(params)