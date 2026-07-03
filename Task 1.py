book_profile = {
    "title": "Основи програмування",
    "author": "Іван Петренко",
    "year": 2023,
    "publisher_info": {
        "name": "Наукова думка",
        "city": "Київ"
    }
}
title = book_profile["title"]
author = book_profile["author"]
publisher_name = book_profile["publisher_info"]["name"]
publish_city = book_profile["publisher_info"]["city"]
print(f"Книга {book_profile['title']} автора {book_profile['author']} була видана у місті {book_profile['publisher_info']['city']}.")

if "year" in book_profile:
    print(book_profile["year"])
else:
    print("Рік видання невідомий")
#Aбо можна так:
print(book_profile.get("year", "Рік видання невідомий"))