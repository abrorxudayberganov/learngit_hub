import psycopg2
import requests


db_info = {
    "database": "blog",
    "user": "postgres",
    "password": "abror",
    "host": "localhost",
    "port": "5432"
}

conn = psycopg2.connect(**db_info)
cursor = conn.cursor()

create_table_query = """
    CREATE TABLE IF NOT EXISTS comments(
        id SERIAL PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        email VARCHAR(255) NOT NULL,
        body text
    );
    """
cursor.execute(create_table_query)
conn.commit()

   
url = 'https://jsonplaceholder.typicode.com/comments'
response = requests.get(url)

if response.status_code == 200:
    comments = response.json()
    for comment in comments:
        insert_query = """
            INSERT INTO comments (name, email, body)
            VALUES (%s, %s, %s) 
        """
        cursor.execute(insert_query, 
                       (comment['name'], 
                        comment['email'], 
                        comment['body']))

    conn.commit()
    print('Database ga muvaffaqiyatli saqlandi!')

else:
    print('Ma\'lumotlar topilmadi !')



select_comments_query = 'select * from comments LIMIT 5;'
cursor.execute(select_comments_query)
comments = cursor.fetchall()
for comment in comments:
    print(comments)


conn.close()       



