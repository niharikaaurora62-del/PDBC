import pymysql

def testDelete():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
    cursor = connection.cursor()
    sql = "delete from CollegeSystem where studentId = 1"
    cursor.execute(sql)
    connection.commit()
    connection.close()
    print("data Delete Successfully")

def testdelete2():
        connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
        cursor = connection.cursor()
        sql = "delete from CollegeSystem where studentId= %s"
        data = (2,)
        cursor.execute(sql, data)
        connection.commit()
        connection.close()
        print("data Delete2 Successfully")

def testdelete3(studentid):
        connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
        cursor = connection.cursor()
        sql = "delete from CollegeSystem where studentId= %s"
        data = (studentid,)
        cursor.execute(sql, data)
        connection.commit()
        connection.close()
        print("data Delete3 Successfully")

testDelete()
testdelete2()
testdelete3(4)