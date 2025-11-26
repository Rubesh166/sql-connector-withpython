import mysql.connector
from tabulate import  tabulate
from Tools.scripts.mailerdaemon import emparse_list_from
from prompt_toolkit import choice
from webcolors import names

con=mysql.connector.connect(
    user="root",
    host="127.0.0.1",
    database="practice",
    passwd="rubeshkarthik166@#$"
)
def insert (name,age,city):
    res=con.cursor()
    sql="insert into users (name,age,city) values(%s,%s,%s)"
    user=(name,age,city)
    res.execute(sql,user)
    con.commit()
    print("data insert successfully !!")
def update(name, age, city, id):
    res = con.cursor()
    sql = "UPDATE users SET name=%s, age=%s, city=%s WHERE id=%s"
    user = (name, age, city, id)
    res.execute(sql, user)
    con.commit()

    print("data update  successfully !!")
def select():
    res=con.cursor()
    sql="select ID,NAME,age,city from users  "
    res.execute(sql)
    result=res.fetchall()
    print(tabulate(result,headers=["ID","NAME","age","city"]))
def delete(id):
    res = con.cursor()
    sql = "delete from users where id=%s"
    user = (id,)
    res.execute(sql, user)
    con.commit()
    print("data delete successfully !!")
while True:
    print("1.insert the data")
    print("2.update the data")
    print("3.select the data")
    print("4.delete the data")
    print("5.exit")
    choice=int(input(" enter the choice :"))
    if choice==1:
        name=input("enter the name:")
        age = input("enter the age:")
        city = input("enter the city:")
        insert(name,age,city)
    elif choice==2:
        id=input("enter the id:")
        name=input("enter the name:")
        age = input("enter the age:")
        city = input("enter the city:")
        update(name,age,city,id)
    elif choice ==3:
        select()
    elif choice ==4:
        id=input("enter the id to delete: ")
        delete(id)
    elif choice==5:
        quit()
    else:
        print("invaild selection plz retry again !!!!")
