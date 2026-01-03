import sqlite3

# connecting sqlit3 db

connection = sqlite3.connect("student.db")




# create a cursor object to insett records, create table


cursor = connection.cursor()


table_info = """
Create table STUDENT (
NAME VATCHAR(25),
CLASS VARCHAR(25),
SECTION VARCHAR(25)
);

"""

cursor.execute(table_info)


# inser records

cursor.execute("""
insert into student values('Max','DSA','A')
""")

cursor.execute("""
insert into student values('Bill','Java','A')
""")

cursor.execute("""
insert into student values('James','Python','A')
""")

cursor.execute("""
insert into student values('jake','ML','A')
""")

cursor.execute("""
insert into student values('Blake','AI','A')
""")


print("Inserting records")
data = cursor.execute("select * from student")
for row in data:
    print(row)

cursor.close()
connection.commit()
connection.close()