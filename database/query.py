from .connect import get_connect

def create_table():
    sql = """
    create table if not exists users(
        id bigserial primary key,
        chad_id bigint not null unique,
        name varchar(100) not null,
        username varchar(100) not null,
        phone varchar(50) not null,
        is_admin bool default false;    

        );
    create table if not exists cars(
        id bigserial primary key,
        brand varchar(100) not null,
        model varchar(50) not null,
        price bigint not null,
        quantity bigint not null default 1

        );
    create table if not exists orders(
        id bigserial primary key,
        user_id bigint references users(id), 
        car_id bigint references cars(id),
        price bigint not null,
        status varchar(50) default 'new'
        phone varchar(50),
        is_admin bool default false;    

        );
    """
    with get_connect() as db:
        with db.cursor() as dbc:
            dbc.execute(sql)

create_table()