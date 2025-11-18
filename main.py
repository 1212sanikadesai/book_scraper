from scrap import BookScraper
from database import Database
import pandas as pd

if __name__ == "__main__":
    scraper = BookScraper()
    db = Database()

    print("Starting Scraping...")
    books_data = scraper.scrape_all_pages()

    # Save to CSV
    df = pd.DataFrame(books_data)
    df.to_csv("books_list.csv", index=False)
    print("CSV saved: books.csv")

    # Save to PostgreSQL
    db.insert_books(books_data)

    print("Scraping + Save Completed Successfully!")
