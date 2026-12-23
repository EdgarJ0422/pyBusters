import requests
from concurrent.futures import ThreadPoolExecutor
import argparse

def check_url(url, words, depth):
    response = requests.get(url)
    if response.status_code == 200:
        print(f"[{response.status_code}] {url}")
        if depth > 1:
            check_url(url, words, depth-1)

def main():

    # Get arguments from command line.
    # First = url to bust.
    # Optional: 
    # wordlist for file to use, by default the provided wordlist.txt
    # recursion for depth to search, by default 1 (no recursion)
    parser = argparse.ArgumentParser(description="pybuster - directory brute forcer")
    parser.add_argument("url", help="Target URL")
    parser.add_argument("-w", "--wordlist", help="Path to wordlist", default="wordlist.txt")
    parser.add_argument("-d", "--depth", help="Depth of recursion", default=1)
    args = parser.parse_args()

    with open(args.wordlist, "r") as f:
        words = [line.strip() for line in f]

    base_url = args.url
    urls = append_wordlist(base_url, words)

    with ThreadPoolExecutor(max_workers=10) as pool:
        pool.map(check_url, urls)

def append_wordlist(url: str, wordlist: list[str]) -> list[str]:
    return [f"{url}/{word}" for word in wordlist]

if __name__ == "__main__":
    main()
