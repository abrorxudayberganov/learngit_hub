# Postgresql => 

import psycopg2

db_info = {
    "database":"blog",
    "user":"postgres",
    "password":"123",
    "host":"localhost",
    "port":"5432"
    
}

conn = psycopg2.connect(**db_info)
cur = conn.cursor()

create_table_blog_query = """ CREATE TABLE IF NOT EXISTS category(
        id SERIAL PRIMARY KEY,
        title varchar(255) not null unique,
        created_at timestamptz default current_timestamp
    
    );
"""


# cur.execute(create_table_blog_query)
# conn.commit()

insert_category_query = """
insert into category(title)
values ('Smartfonlar'),
       ('Muzlatgichlar');
"""

# cur.execute(insert_category_query)

# conn.commit()

select_category_list_query = """select * from category;"""

cur.execute(select_category_list_query)

# fetchall ,

categories = cur.fetchall()

category = """select * from category where id = 1;""" # smartfon
cur.execute(category)

category = cur.fetchone()
print(category)



# for category in categories:
#     print(category)