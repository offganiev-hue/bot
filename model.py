import asyncpg
import os
from dotenv import load_dotenv

load_dotenv()
conn = None


async  def connect():
    global conn
    try:
        conn = await asyncpg.create_pool(
            database=os.getenv('DATABASE'), 
            password=os.getenv('PASSWORD'),
            user=os.getenv('USER_DB'),
            port=5432,
            host='localhost'
        )
        print('conected')
    except Exception as e:
        print(e, ' wrong on conect ')

async def create_tables():
    try:
        await conn.execute("""CREATE TABLE  IF NOT EXISTS Event(
            id SERIAL PRIMARY KEY,
            title VARCHAR(255) NOT NULL,
            description VARCHAR(255),
            ticket_price NUMERIC(10, 2) CHECK(ticket_price > 0)
        );
        
        CREATE TABLE  IF NOT EXISTS Booking(
            id SERIAL PRIMARY KEY,
            tg_id bigint not null,
            event_id int references event(id),
            full_name varchar(255) not null,
            phone varchar(20) not null
        );
        
    """)
        print('table created success')
    except Exception as e:
        print(e, 'wrong on create table')



async def add_db(title, description, ticket_price, photo_id):
        try:
            await conn.execute("""INSERT INTO Event(title, description, ticket_price )
            VALUES($1, $2, $3)""", title, description, ticket_price)
            print('added to db')
            return True
        except Exception as e:
             print(e, 'wrong on add')
             return False


async def get_events():
    try:
        return await conn.fetch(
            "SELECT id, title, description, ticket_price FROM Event ORDER BY id"
        )
    except Exception as e:
        print(e, 'wrong on get event')
        return []