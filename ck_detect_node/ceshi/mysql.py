# -- coding: utf-8 --
#!/usr/bin/python
# -*- coding: UTF-8 -*-

import MySQLdb

# 打开数据库连接
db = MySQLdb.connect("localhost", "root", "123456", "test", charset='utf8' )

# 使用cursor()方法获取操作游标
cursor = db.cursor()

# 使用execute方法执行SQL语句
cursor.execute("SELECT VERSION()")

# 使用 fetchone() 方法获取一条数据
data = cursor.fetchone()

print("Database version : %s " % data)

# 关闭数据库连接
db.close()

# # 连接到MySQL数据库
# db = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="123456",
#     database="test"
# )
#
# # 创建游标
# cursor = db.cursor()
