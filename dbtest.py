import pymysql 
def dbconnect() : 
    conn = pymysql.connect(host="127.0.0.1", user="root", \
                           password="root", db="sqldb",charset="utf8")
    print("연결완료")
    return conn 
def selectUserAll( ) : 
    conn = dbconnect() ;
    cur = conn.cursor() 
    cur.execute("select * from usertbl") 
    result = { "members" : [] }
    i = 0
    while(True) :
        row = cur.fetchone() 
        if row == None : 
            break;
        data1 = row[0] 
        data2 = row[1] 
        data3 = row[2] 
        data4 = row[3] 
        print( f"사용자id : {data1} 이름 {data2} 생년 {data3} 주소: {data4}") 
        result["members"].append(  { "userid" : data1, "name": data2,\
                                 "birthYear": data3, "addr": data4  } )
        i=i+1;
    conn.close()
    return result["members"]; 

def insertUser( ) :
    conn = dbconnect() ;
    cur = conn.cursor() 
    while(True) :
        print(" << 새로은 사용자 등록 >> ") 
        data1 = input(" 사용자 ID ==> ") 
        if data1 == '' : 
            print("사용자 등록을 마칩니다.")
            break
        data2 = input(" 사용자 이름 ==> ") 
        data3 = input(" 사용자 생년 ==> ") 
        data4 = input(" 사용자 주소 ==> ")  
        sql = f"insert into usertbl (userid,name,birthYear,addr) values \
               ('{data1}','{data2}',{data3},'{data4}' )" 
        cur.execute(sql) 
    conn.commit() 
    conn.close()
def main() : 
    selectUserAll( ) 
    
if __name__ == '__main__' :
    main()