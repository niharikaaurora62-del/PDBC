import pymysql

def testcreate():
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
    cursor = connection.cursor()
    sql = "Create Table CollegeSystem (studentId int  PRIMARY KEY,studentName varchar(100),branch varchar(100),semester int, cgpg double) "
    cursor.execute(sql)
    connection.commit()
    connection.close()
    print("Table Created Successfully")
testcreate()