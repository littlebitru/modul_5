import json

class Model:
    def __init__(self, title, text, author):
        self.title = title
        self.text = text
        self.author = author

    def save(self, filename="data.json"):
        data = {
            "title": self.title,
            "text": self.text,
            "author": self.author
        }
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)



post = Model("Какой-то заголовок", "Текст поста", "Какой-то автор")
post.save()
