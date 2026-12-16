"""HTML Parser - Part 2
https://www.hackerrank.com/challenges/html-parser-part-2/problem
Subdomain: Regex and Parsing | Difficulty: Easy

Override handle_comment and handle_data. A comment is multi-line when its
text contains a newline; data that is only a newline is skipped.
"""

from html.parser import HTMLParser


class MyHTMLParser(HTMLParser):
    def handle_comment(self, data):
        if "\n" in data:
            print(">>> Multi-line Comment")
        else:
            print(">>> Single-line Comment")
        print(data)

    def handle_data(self, data):
        if data == "\n":
            return
        print(">>> Data")
        print(data)


if __name__ == "__main__":
    html = ""
    for _ in range(int(input())):
        html += input().rstrip() + "\n"
    parser = MyHTMLParser()
    parser.feed(html)
    parser.close()
