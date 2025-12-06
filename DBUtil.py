import mysql.connector
from mysql.connector import Error


# 连接数据库
def get_conn():
    return mysql.connector.connect(
        host='localhost',
        port='3307',
        user='root',
        password='root',
        database='spiderflow',
        charset='utf8mb4',
        autocommit=True  # 自动提交，也可手动控制
    )


# 写数据（插入/更新/删除
def write_data(data_list):
    conn = get_conn()
    cursor = conn.cursor()
    try:

        sql="insert into spiderflow.newtable (img_path,title,price,status,description,upc)values(%s,%s,%s,%s,%s,%s)"

        cursor.executemany(sql, data_list)
        print(f"成功插入 {cursor.rowcount} 条数据")
    except Error as e:
        print(f"写入失败: {e}")
        conn.rollback()
    finally:
        cursor.close()
        conn.close()


# 读数据
def read_data(sql:str):
    conn = get_conn()
    cursor = conn.cursor(dictionary=True)  # 返回字典格式，方便取字段名
    try:
        cursor.execute(sql)
        results = cursor.fetchall()
        for row in results:
            print(row['name'], row['price'])
    except Error as e:
        print(f"查询失败: {e}")
    finally:
        cursor.close()
        conn.close()


# 调用示例
if __name__ == '__main__':
    conn = get_conn()
    cursor = conn.cursor(dictionary=True)  # 返回字典格式，方便取字段名

    write_data([('aaa','aaa','aaa','aaa','aaa','aaa')])