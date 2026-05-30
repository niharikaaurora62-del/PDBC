import pymysql

def testread1():
        connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
        cursor = connection.cursor()
        sql = "select * from CollegeSystem"
        cursor.execute(sql)
        data = cursor.fetchall()
        for row in data:
            print(row)
        connection.commit()
        connection.close()

        print("data Read Successfully")

def testread2():
        connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
        cursor = connection.cursor()
        sql = "select * from CollegeSystem"
        cursor.execute(sql)
        data = cursor.fetchall()
        columnName = ('studentid', 'studentname', 'branch', 'semester','cgpg')
        for x in data:
            print(x)
            print({columnName[i]: x[i] for i, _ in enumerate(x)})
        connection.commit()
        connection.close()

def testRead3():
        connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
        cursor = connection.cursor()

        # sql = "select * from CollegeSystem"
        sql = "select * from CollegeSystem where studentid = 1"
        # sql = "select * from CollegeSystem where studentname = 'Update2'"
        # sql = "select * from CollegeSystem where studentname like 'u%'"
        # sql = "select * from CollegeSystem where branch= "MSC(CS)""

        print('sql => ', sql)
        cursor.execute(sql)
        result = cursor.fetchall()
        for data in result:
            print(data[0], '\t', data[1], '\t', data[2])
        connection.commit()
        connection.close()

def testRead4(studentid, studentname, branch):
        connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
        cursor = connection.cursor()

        sql = 'select * from CollegeSystem'
        if studentid != 0:
            sql += " where studentid = " + str(studentid)
        if studentname != '':
            sql += " and studentname like '" + studentname + "%'"
        if branch != '':
            sql += " and branch like '" + branch + "%'"

        print('sql => ', sql)
        cursor.execute(sql)
        result = cursor.fetchall()
        for data in result:
            print(data[0], '\t', data[1], '\t', data[2])

        connection.commit()
        connection.close()

testread1()
testread2()
testRead3()
testRead4(4, 'Update', 'MBA')

