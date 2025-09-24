import psycopg2

db_info = {
    "database": "blog",
    "user": "postgres",
    "password": "abror",
    "host": "localhost",
    "port": "5432"
}

def create_table(connection):
    cursor = connection.cursor()
    create_table_query = """
    CREATE TABLE IF NOT EXISTS product(
        id SERIAL PRIMARY KEY,
        product_name VARCHAR(255) NOT NULL,
        product_color VARCHAR(255) NOT NULL,
        product_price VARCHAR(255) NOT NULL,
        created_at TIMESTAMPTZ DEFAULT current_timestamp
    );
    """
    cursor.execute(create_table_query)
    connection.commit()
    cursor.close()

def insert_products(connection):
    cursor = connection.cursor()
    insert_query = """
    INSERT INTO product(product_name, product_color, product_price)
    VALUES
        ('apple', 'red', '10_000'),
        ('banana', 'black', '15_000'),
        ('strawberry', 'white', '5_000')
    ON CONFLICT DO NOTHING;
    """
    cursor.execute(insert_query)
    connection.commit()
    cursor.close()

def get_all_products(connection):
    cursor = connection.cursor()
    select_query = "SELECT * FROM product;"
    cursor.execute(select_query)
    product_list = cursor.fetchall()
    cursor.close()
    return product_list

def main():
    connection = psycopg2.connect(**db_info)
    try:
        create_table(connection)
        insert_products(connection)
        products = get_all_products(connection)

        for product in products:
            print(product)
    finally:
        connection.close()

if __name__ == "__main__":
    main()
