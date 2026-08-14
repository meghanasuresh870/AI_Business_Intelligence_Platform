from connection import get_engine


engine = get_engine()


try:
    with engine.connect():
        print("Database connected successfully!")

except Exception as e:
    print("Database connection failed.")
    print(e)