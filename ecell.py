import mysql.connector as con
mydb = con.connect(host='localhost',user='root',password='12345',database='startupcomp')
if mydb.is_connected():
    print('succesfully connected to mysql database')
def list_database():
    mydb= con.connect(host='localhost',user='root',password='12345',database='startupcomp')
    mycursor=mydb.cursor()
    sql="show tables"
    mycursor.execute(sql)
    for i in mycursor:
        print(i)
    mydb.close()
def list_table():
    mydb= con.connect(host='localhost',user='root',password='12345',database='startupcomp')
    mycursor=mydb.cursor()
    sql="describe registrationpage"
    mycursor.execute(sql)
    result=mycursor.fetchall()
    for i in result:
        print(i)
    mydb.close()
def regisration_detail():
    while True:
        print("1.Add more registrations")
        print("2.delete required registration")
        print("3.check all regisrations")
        print("4.back(main menu)")
        u=int(input("Enter your choice:"))
        if u==1:
            add_details()
        if u==2:
            delete_details()
        if u==3:
            all_registrations()
        if u==4:
            break
def add_details():
    mydb= con.connect(host='localhost',user='root',password='12345',database='startupcomp')
    mycursor=mydb.cursor()
    sql="insert into registrationpage(stuname,stuemail,phonenumber,team_name,stuidea) values (%s,%s,%s,%s,%s)"
    stuname=input("Enter the Students name:")
    stuemail=input("Enter your email ID:")
    phoneno=int(input("Enter your phone number:"))
    teamname=input("Enter your Team Name:")
    idea=input("Enter your idea:")
    val=(stuname,stuemail,phoneno,teamname,idea)
    mycursor.execute(sql,val)
    mydb.commit()
    print("Registration added successfully.")
    mydb.close()
def delete_details():
    mydb= con.connect(host='localhost',user='root',password='12345',database='startupcomp')
    mycursor=mydb.cursor()
    team_name=input("Enter team name :")
    sql="delete from registrationpage where team_name=%s;"
    val=(team_name,)
    mycursor.execute(sql,val)
    mydb.commit()
    print("Record(s) deleted")
    mydb.close()
def all_registrations():
    mydb= con.connect(host='localhost',user='root',password='12345',database='startupcomp')
    mycursor=mydb.cursor()
    sql="select * from registrationpage;"
    mycursor.execute(sql)
    result = mycursor.fetchall()
    for row in result:
        print(row)
    mydb.close()
    
    
    
    
def intro(): 
    print("|=============  WELCOME TO STARTUP PITCH COMPETITION ==============| ") 
    print("|======================  UIET KURUKSHETRA ======================|")
    print(" |=======  MADE BY :  JASMINE KAUR(AIML 1ST YEAR)  =======| ")                       
intro() 



while True:
    print("STARTUP PITCH COMPETITION")
    print("1.DATABASE SETUP")
    print("2.TABLE DISCRIPTION")
    print("3.REGISTRATION MANAGEMENT")
    print("4. EXIST")
    n=int(input("Enter your choice:"))
    if n==1:
        list_database()
    if n==2:
        list_table()
    if n==3:
        regisration_detail()
    if n==4:
        break




    
    
    
            
    
        
    

    

