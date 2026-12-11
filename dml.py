import mysql.connector
import datetime

from db_config import *

def insert_member_data(cid,name,address,phone_number):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("insert into member(cid,name,address,phone_number) values(%s,%s,%s,%s);",(cid,name,address,phone_number))
    conn.commit()
    cur.close()
    conn.close()
    print(f'add to member ')

def insert_trainer_data(name,field,address,phone_number):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("insert into trainer(name,field,address,phone_number) values(%s,%s,%s,%s);",(name,field,address,phone_number))
    conn.commit()
    cur.close()
    conn.close()
    print(f'add to trainer ')


def insert_class_data(name,time,price,capacity,trainer_id):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("insert into class(name,time,price,capacity,trainer_id) values(%s,%s,%s,%s,%s);",(name,time,price,capacity,trainer_id))
    conn.commit()
    cur.close()
    conn.close()
    print(f'add to class ')

def insert_registerd_data(date,member_cid):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("insert into registered(date,member_cid) values(%s,%s);",(date,member_cid))
    conn.commit()
    reg_id=cur.lastrowid
    cur.close()
    conn.close()
    print(f'add to registerd with id{reg_id} ')
    return reg_id
    

def insert_each_class_data(class_id,register_id):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("insert into each_class(class_id,register_id) values(%s,%s);",(class_id,register_id))
    conn.commit()
    cur.close()
    conn.close()
    print(f'add to each_class ')


def insert_subscription_data(name,start_date,end_date,price):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("insert into subscription(name,start_date,end_date,price) values(%s,%s,%s,%s);",(name,start_date,end_date,price))
    conn.commit()
    cur.close()
    conn.close()
    print(f'add to subscription ')


def insert_member_subscription_data(sub_id,register_id):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("insert into member_subscription(sub_id,register_id) values(%s,%s);",(sub_id,register_id))
    conn.commit()
    cur.close()
    conn.close()
    print(f'add to subscription ')



def delete_class_data(class_id):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("delete from each_class where sub_id=%s",(class_id,) )
    cur.execute("delete from class where `class_id`=%s",(class_id,))
    conn.commit()
    cur.close()
    conn.close()
    print(f'DELETE FROM class ')


def delete_subscription_data(sub_id):
    conn=mysql.connector.connect(**db_config)
    cur=conn.cursor()
    cur.execute("delete from member_subscription where sub_id=%s",(sub_id,) )
    cur.execute("delete from subscription where id=%s",(sub_id,) )
    conn.commit()
    cur.close()
    conn.close()
    print('DELETE FROM subscription')


if __name__=="__main__":    
    insert_trainer_data('اریا','بدنسازی','تهران','09122756347')
    insert_trainer_data('علی','کراس فیت','تهران','09134556349')
    insert_trainer_data('اوا','پیلاتس','تهران','09123473582')
    insert_trainer_data('سارا','یوگا','تهران','09100773677')
    insert_class_data('یوگا','10:11','500','16','4')
    insert_class_data('پیلاتس','11:12','500','10','3')
    insert_subscription_data('تردمیل','10/2','12/3',500)


