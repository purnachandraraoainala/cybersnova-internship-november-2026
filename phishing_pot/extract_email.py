from email import policy
from email.parser import BytesParser
from html.parser import HTMLParser

class EmailText(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = []
        self.text = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.links.append(href)

    def handle_data(self, data):
        data = data.strip()
        if data:
            self.text.append(data)

with open("email/sample-10.eml", "rb") as f:
    msg = BytesParser(policy=policy.default).parse(f)

parser = EmailText()

for part in msg.walk():
    if part.get_content_type() == "text/html":
        parser.feed(part.get_content())
        break

print("EMAIL READABLE TEXT")
print("-" * 50)

for line in parser.text:
    print(line)

print("\nEMAIL LINKS")
print("-" * 50)

for link in parser.links:
    print(link)
