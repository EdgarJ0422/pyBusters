import requests
from concurrent.futures import ThreadPoolExecutor
import argparse

def check_url(url):
    try:
        # Without a timeout, a silent server blocks this thread
        response=requests.get(url, timeout=5)
    except requests.RequestException as error:
        print(f"[error] {url}: {type(error).__name__}")
        return None
    if response.status_code == 200:
        print(f"[{response.status_code}] {url}")
        # Hand it back so the next level can search inside it
        return url
    return None

def main():

    # Get arguments from command line.
    # First = url to bust.
    # Optional: 
    # wordlist for file to use, by default the provided wordlist.txt
    # recursion for depth to search, by default 1 (no recursion)
    parser = argparse.ArgumentParser(
        description="Directory brute forcer for sites you "
                    "are authorized to test"
    )
    parser.add_argument("url", help="Target URL")
    parser.add_argument("-w", "--wordlist", help="Path to wordlist", default="wordlist.txt")
    parser.add_argument("-d", "--depth", type=int, default=1,
                        help="Depth of recursion")
    args = parser.parse_args()

    with open(args.wordlist, "r") as f:
        words = [line.strip() for line in f]

    # Each round searches inside the pages the last round found
    to_scan = [args.url.rstrip("/")]
    with ThreadPoolExecutor(max_workers=10) as pool:
        for _ in range(args.depth):
            urls=[]
            for base in to_scan:
                urls+= append_wordlist(base, words)
            # list() reads every result, so thread crashes

            results=list(pool.map(check_url, urls))
            to_scan= [url for url in results if url]
        
def append_wordlist(url: str, wordlist: list[str]) -> list[str]:
    return [f"{url}/{word}" for word in wordlist]

if __name__ == "__main__":
    main()
