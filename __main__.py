import json

import requests
import bs4
from bs4 import BeautifulSoup


def main() -> None:
    parse_game_infos(1)


def parse_tags() -> None:
    tags = {}

    for i in range(1, 16):
        with open(f"html/{i}.html") as html_file:
            soup = BeautifulSoup(html_file, "html.parser")

            for a in soup.find_all("a", class_="tag_title"):
                tags[a.text] = a["href"].split("/")[-1]

    json.dump(tags, open("tags.json", "w"), indent=4)

def parse_game_infos(page_number: int) -> None:
    session = requests.Session()

    html = session.get("https://itch.io/games", 
        params={"page": page_number},
        allow_redirects=True
    ).text

    soup = BeautifulSoup(html, "lxml")

    game_cells = soup.find_all("div", class_="game_cell")
    game_infos = []
    for game_cell in game_cells:
        game_info = {
            "url": get_url(game_cell), 
            "image_url": get_image_url(game_cell),
            "title": get_title(game_cell),
            "text": get_text(game_cell),
            "author": get_author(game_cell),
            "genre": get_genre(game_cell),
            "platforms": get_platforms(game_cell)
        }
        game_infos.append(game_info)

    with open("game_infos.json", "w") as f:
        json.dump(game_infos, f, indent=4)

def get_url(game_cell: bs4.element.Tag) -> str:
    url_html = game_cell.find("a", class_="thumb_link")
    return url_html["href"] if url_html is not None else ""

def get_image_url(game_cell: bs4.element.Tag) -> str:
    image_url = game_cell.find("img")
    return image_url["data-lazy_src"] if image_url is not None else ""

def get_title(game_cell: bs4.element.Tag) -> str:
    title_html = game_cell.find("a", class_="title")
    return title_html.text if title_html is not None else ""

def get_text(game_cell: bs4.element.Tag) -> str:
    text_html = game_cell.find("div", class_="game_text")
    return text_html.text if text_html is not None else ""

def get_author(game_cell: bs4.element.Tag) -> str:
    author_html = game_cell.find("div", class_="game_author")
    return author_html.text if author_html is not None else ""

def get_genre(game_cell: bs4.element.Tag) -> str:
    genre_html = game_cell.find("div", class_="game_genre")
    return genre_html.text if genre_html is not None else ""

def get_platforms(game_cell: bs4.element.Tag) -> list[str]:
    game_platforms_html = game_cell.find("div", class_="game_platform")
    game_platforms = []
    if game_platforms_html is not None:
        game_platform_spans = game_platforms_html.find_all("span")

        for game_platform_span in game_platform_spans:
            game_platforms.append(tuple(game_platform_span["class"])[-1])

    return game_platforms


if __name__ == "__main__":
    main()
