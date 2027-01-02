import pyperclip
import requests
from bs4 import BeautifulSoup

from .util import console


def get_bytes(url: str) -> bytes:
    response = requests.get(url)
    response.raise_for_status()
    response.encoding = response.apparent_encoding
    return response.content


def get_title(response_content: bytes) -> str:
    soup = BeautifulSoup(response_content, "lxml")
    return "" if soup.title is None else soup.title.text.strip()


def get_title_from_url(url: str, markdown: bool = False) -> str:
    response_bytes = get_bytes(url)
    title = get_title(response_bytes)
    return f"[{title}]({url})" if markdown else title


def normalize_url(user_input_url: str) -> str:
    if user_input_url.startswith(("https://", "http://")):
        return user_input_url
    return "https://" + user_input_url


def main(user_input_url: str, is_markdown: bool, *, verbosity: int = 0) -> None:
    url = normalize_url(user_input_url)
    if verbosity >= 0:
        console.print("[bold]Requesting...:", url)
    if verbosity > 0:
        console.print("Output format:", "Markdown" if is_markdown else "plain text")
    to_copied = get_title_from_url(url, is_markdown)
    pyperclip.copy(to_copied)  # type: ignore
    if verbosity >= 0:
        console.print("Success!:thumbs_up:", style="bold green")
        if verbosity > 1:
            console.print("Characters copied:", len(to_copied))
        console.print("Copied to the clipboard:", style="bold")
    print(to_copied)
