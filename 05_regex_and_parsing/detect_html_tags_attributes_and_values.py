"""Detect HTML Tags, Attributes and Attribute Values
https://www.hackerrank.com/challenges/detect-html-tags-attributes-and-attribute-values/problem
Subdomain: Regex and Parsing | Difficulty: Easy

HTMLParser already knows how to read tags that span several lines, quoted
values and comments (it skips comments unless handle_comment is defined), so
it is more reliable here than a hand-written regex.
"""

from html.parser import HTMLParser


class TagPrinter(HTMLParser):
    def handle_starttag(self, tag, attrs):
        print(tag)
        for name, value in attrs:
            print(f"-> {name} > {value}")

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)


if __name__ == "__main__":
    html = "\n".join(input() for _ in range(int(input())))
    parser = TagPrinter()
    parser.feed(html)
    parser.close()
