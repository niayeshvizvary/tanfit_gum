import mysql.connector

from db_config import *

def member_data(cid):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("select * from member where cid=%s;",(cid,))
    data=cur.fetchall()
    cur.close()
    conn.close()
    return data

def trainer_data():
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("select * from trainer")
    data=cur.fetchall()
    cur.close()
    conn.close()
    return data


def get_class_data():
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("select * from class ")
    data=cur.fetchall()
    cur.close()
    conn.close()
    return data


def registerd_data():
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("select * from registered ")
    data=cur.fetchall()
    cur.close()
    conn.close()
    return data

def each_class_data(id):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("select * from each_class where register_id=%s;",(id,))
    data=cur.fetchall()
    cur.close()
    conn.close()
    return data
def all_each_class_data():
    conn = mysql.connector.connect(**db_config)
    cur = conn.cursor()
    cur.execute("select * from each_class")
    data = cur.fetchall()
    cur.close()
    conn.close()
    return data


def subscription_data():
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("select * from subscription ")
    data=cur.fetchall()
    cur.close()
    conn.close()
    return data

def member_subscription_data(id):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("select * from member_subscription where  register_id=%s;",(id,))
    data=cur.fetchall()
    cur.close()
    conn.close()
    return data



if __name__=="__main__": 
    data=get_class_data()
    print(data)


