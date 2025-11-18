from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from models import Base, Book

class Database:
    def __init__(self):
        # Update this according to your DB
        DATABASE_URL = "postgresql://postgres:Sanika%40123@localhost:5432/booksdb"

        self.engine = create_engine(DATABASE_URL)
        Base.metadata.create_all(self.engine)
        self.Session = sessionmaker(bind=self.engine)

    def insert_books(self, book_list):
        session = self.Session()
        try:
            session.add_all([Book(**book) for book in book_list])
            session.commit()
            print(f"Inserted {len(book_list)} records successfully")
        except Exception as e:
            session.rollback()
            print("Error inserting:", e)
        finally:
            session.close()
