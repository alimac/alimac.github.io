import os
import re
import json

files = os.listdir("images/")
book_cloth = []
end_paper = []

for f in files:
    if re.match("\\.", f):
        continue

    data = {
        "text": re.sub("\\.(avif|jpg|png)", "", f).replace("_", " "),
        "img": "images/" + f
    }

    if re.match(".*Bookcloth", f):
        book_cloth.append(data)
    else:
        end_paper.append(data)

print(json.dumps(end_paper, indent=4))

print()

print(json.dumps(book_cloth, indent=4))
