from db import DBConnect , db_info

def create_table_product():
    create_table_query = '''create table products(
        id SERIAL PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        price FLOAT4 NOT NULL,
        description text,
        created_at TIMESTAMPTZ DEFAULT CURRENT_TIMESTAMP
        );
    '''
    
    with DBConnect(db_info) as cur:
        cur.execute(create_table_query)
        
    print('Product table successfully created')
    
    
# create_table_product()
