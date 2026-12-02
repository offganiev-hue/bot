import asyncpg
import os
from dotenv import load_dotenv

load_dotenv()
conn = None

async def connect():
    global conn
    try:
        conn = await asyncpg.connect(
            database=os.getenv('DATABASE'),
            password=os.getenv('PASSWORD'),
            user=os.getenv('USER_DB'),
            port=5432,
            host='localhost'
        )
        print('connected')
    except Exception as e:
        print(e,'wrong on connect')
        raise

async def create_tables():
    try:
        await conn.execute('''CREATE TABLE IF NOT EXISTS Vacancy(
            id serial primary key,
            title varchar(255) not null,
            company varchar(200) not null,
            salary numeric(10,2) not null check(salary > 0)
        );
        CREATE TABLE IF NOT EXISTS Application(
            id serial primary key,
            tg_id bigint not null,
            vacancy_id int references Vacancy(id) on delete cascade,
            full_name varchar(200) not null,
            phone varchar(20) not null
        );''')
        print('table created')
    except Exception as e:
        print(e,'error on create tables')
        raise

async def insert_vac(title,company,salary):
    try:
        await conn.execute('''INSERT INTO Vacancy(title,company,salary) values($1,$2,$3)''',title,company,salary)
        print('vacancy inserted')
    except Exception as e:
        print(e,'error on insert')
        raise

async def show_vacancy():
    try:
        return await conn.fetch(
            "SELECT id,title,company,salary FROM Vacancy ORDER BY id"
        )
    except Exception as e:
        print(e,'wrong on get Vacancy')
        raise