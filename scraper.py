import sys  # It help to take input from command line and it also have system related information.
import re  # it use for matching pattern and word matching.
import requests  # It use for user to server communication (data exchange with the help of https and apis through dns)
from bs4 import BeautifulSoup  # It convert raw html text into readable form, make easy to extract title body and links.
from collections import Counter  # It provide specialized container like list, dict.
import urllib3  # It use to check website is ssl certified or not mean secure or not..

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)


def page_load(website_link):
    try:
        user_identity = {"User-Agent": "Mozilla/5.0"}  # Mozilla provide browser identity otherwise request looks like bot.
        response = requests.get(website_link, timeout=5, headers=user_identity, verify=False)

        response.raise_for_status()

        return response.text
    except:
        print("Error occurred while loading page")
        return None


def read_page(html_page):
    data = BeautifulSoup(html_page, "html.parser")  # Parsing raw text into readable format.
    
    if data.title:
        page_name = data.title.string
    else:
        page_name = "Title not found"

    body_text = ""
    if data.body:
        body_text = data.body.get_text(" ", strip=True)

    all_links_list = []

    for all_anchor_tag in data.find_all("a"):
        clean_link = all_anchor_tag.get("href")  # Extract hyperlink

        if clean_link:
            all_links_list.append(clean_link)

    return page_name, body_text, all_links_list


def count_words(text):
    lower_text = text.lower()
    separate_list_words = re.findall(r"[A-Za-z0-9]+", lower_text)
    return Counter(separate_list_words)


def run(website_link, name):
    print("\n", name)

    page = page_load(website_link)

    if page is None:
        return

    title, text, links = read_page(page)

    print("Page title:", title)
    print("\nSome text from page:\n", text[:500])

    print("\nLinks found:")
    for l in links:
        print(l)


if len(sys.argv) < 2:
    print("Run like this: python scraper.py <URL>")
    sys.exit(1)

# If one or more websites are given
for i in range(1, len(sys.argv)):
    run(sys.argv[i], f"Page {i}")
