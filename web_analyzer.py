# Andrew Dang 30209972


import re
from collections import Counter

import matplotlib.pyplot as plt
import requests
from bs4 import BeautifulSoup


URL = "https://en.wikipedia.org/wiki/University_of_Calgary"
HEADERS = {
    "User-Agent": "lab07-web-analyzer"
}

GROUP_TITLE = "Group_#22"

def fetch_page(url: str) -> BeautifulSoup:
    try:
        response = requests.get(url, headers=HEADERS, timeout=15)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, "html.parser")
        print(f"Successfully fetched content from {url}\n")
        return soup
    except Exception as e:
        print(f"Error fetching content: {e}")
        raise


def count_html_elements(soup: BeautifulSoup):
    headings_count = len(soup.find_all(["h1", "h2", "h3", "h4", "h5", "h6"]))
    links_count = len(soup.find_all("a"))
    paragraphs = soup.find_all("p")
    paragraphs_count = len(paragraphs)
    return headings_count, links_count, paragraphs_count, paragraphs


def top_words(text: str, n: int = 5):
    words = re.findall(r"\b\w+\b", text.lower())
    word_counts = Counter(words)
    return word_counts.most_common(n)


def keyword_count(text: str, keyword: str) -> int:
    return len(re.findall(rf"\b{re.escape(keyword.lower())}\b", text.lower()))


def find_longest_paragraph(paragraphs):
    valid_paragraphs = []

    for p in paragraphs:
        paragraph_text = p.get_text(" ", strip=True)
        words = re.findall(r"\b\w+\b", paragraph_text)
        if len(words) >= 5:
            valid_paragraphs.append((paragraph_text, len(words)))

    if not valid_paragraphs:
        return None, 0

    longest_paragraph, word_count = max(valid_paragraphs, key=lambda item: item[1])
    return longest_paragraph, word_count


def plot_counts(headings_count: int, links_count: int, paragraphs_count: int):
    labels = ["Headings", "Links", "Paragraphs"]
    values = [headings_count, links_count, paragraphs_count]

    plt.bar(labels, values)
    plt.title(GROUP_TITLE)
    plt.ylabel("Count")
    plt.xlabel("HTML Elements")
    plt.tight_layout()
    # plt.savefig("web_analysis_results.png")
    plt.show()


if __name__ == "__main__":
    soup = fetch_page(URL)

    print("PRETTIFIED HTML:\n")
    print(soup.prettify())

    headings_count, links_count, paragraphs_count, paragraphs = count_html_elements(soup)
    print("\nHTML ELEMENT COUNTS")
    print(f"Total headings (h1-h6): {headings_count}")
    print(f"Total links (a tags): {links_count}")
    print(f"Total paragraphs (p tags): {paragraphs_count}")

    page_text = soup.get_text(separator=" ", strip=True)

    print("\nTOP 5 MOST FREQUENT WORDS")
    for word, count in top_words(page_text, 5):
        print(f"{word}: {count}")

    keyword = input("\nEnter a keyword to search for: ").strip()
    if keyword:
        count = keyword_count(page_text, keyword)
        print(f'The keyword "{keyword}" appears {count} time(s) in the webpage content.')
    else:
        print("No keyword entered.")

    longest_paragraph, word_count = find_longest_paragraph(paragraphs)
    print("\nLONGEST PARAGRAPH")
    if longest_paragraph:
        print(f"Word count: {word_count}")
        print(longest_paragraph)
    else:
        print("No valid paragraph found.")

    plot_counts(headings_count, links_count, paragraphs_count)
