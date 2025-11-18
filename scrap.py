import requests
from bs4 import BeautifulSoup

BASE_URL = "http://books.toscrape.com/"

class BookScraper:

    def get_rating(self, class_str):
        rating_map = {
            "One": "1",
            "Two": "2",
            "Three": "3",
            "Four": "4",
            "Five": "5",
        }
        for key in rating_map:
            if key in class_str:
                return rating_map[key]
        return None

    def parse_page(self, url):
        response = requests.get(url)
        soup = BeautifulSoup(response.text, "lxml")

        books = []

        for product in soup.select("article.product_pod"):
            title = product.h3.a["title"]

            price = product.select_one(".price_color").text.replace("Â", "").replace("£", "").strip()

            rating_class = product.p["class"]
            rating = self.get_rating(" ".join(rating_class))

            stock = product.select_one(".instock.availability").text.strip()

            books.append({
                "title": title,
                "price": float(price),
                "rating": rating,
                "stock": stock
            })

        return books

    def scrape_all_pages(self):
        all_books = []
        page = 1

        while True:
            print(f"Scraping page {page} ...")
            url = BASE_URL + f"catalogue/page-{page}.html"

            response = requests.get(url)
            if response.status_code != 200:
                break

            books = self.parse_page(url)
            if not books:
                break

            all_books.extend(books)
            page += 1

        print(f"Total books scraped: {len(all_books)}")
        return all_books
