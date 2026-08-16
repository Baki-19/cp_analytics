from bs4 import BeautifulSoup


def parse_profile(html: str):
    soup = BeautifulSoup(html, "html.parser")

    return {
        "title": soup.title.string if soup.title else None
    }