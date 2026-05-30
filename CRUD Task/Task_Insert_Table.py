import pymysql

# def testinsert():
#     connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
#     cursor = connection.cursor()
#     sql = "INSERT INTO CollegeSystem VALUES (1,'Niharika Aurora','MBA(BA)', 2,8.5)"
#     cursor.execute(sql)
#     connection.commit()
#     connection.close()
#     print("Data Inserted Successfully")

# def testinsert2():
#     connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
#     cursor = connection.cursor()
#     sql = "INSERT INTO CollegeSystem VALUES (%s, %s, %s,%s,%s)"
#     data = (2, 'Anjali Yadav','MCA',4,7.8)
#     cursor.execute(sql, data)
#     connection.commit()
#     connection.close()
#     print("Data Inserted2 Successfully")

# def testInsert3(studentId, studentName, branch, semester, cgpg):
#      connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
#      cursor = connection.cursor()
#      sql = "insert into CollegeSystem values(%s, %s, %s, %s, %s)"
#      data = (studentId, studentName, branch, semester, cgpg)
#      cursor.execute(sql, data)
#      connection.commit()
#      connection.close()
#      print('data inserted3 successfully')

def testInsert4(data={}):
    studentid = data['studentid']
    studentname = data['studentname']
    branch = data['branch']
    semester = data['semester']
    cgpg = data['cgpg']
    connection = pymysql.connect(host='localhost', port=3306, user='root', password='root', database='task')
    cursor = connection.cursor()
    sql = "insert into CollegeSystem values(%s, %s, %s, %s, %s)"
    data = (studentid, studentname, branch, semester, cgpg)
    cursor.execute(sql, data)
    connection.commit()
    connection.close()
    print('data inserted4 successfully')

#testinsert()
#testinsert2()
# testInsert3(3, 'Sneha Gautam', 'MTech',1,8.4)
testInsert4({'studentid': 4,
              'studentname': 'Roma Sachdeva',
              'branch': 'MSC(CS)',
              'semester': 3,
              'cgpg': 7.9})
