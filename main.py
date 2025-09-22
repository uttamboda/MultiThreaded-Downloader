import threading
from concurrent.futures import ThreadPoolExecutor
from downloader import download_file, get_filename_from_url

MAX_THREADS = 5  # Adjust as needed

def main():
    try:
        with open('urls.txt', 'r') as file:
            urls = [line.strip() for line in file if line.strip()]
    except FileNotFoundError:
        print("❌ Error: 'urls.txt' file not found.")
        return

    if not urls:
        print("⚠️ No URLs found in 'urls.txt'. Please add some download links.")
        return

    with ThreadPoolExecutor(max_workers=MAX_THREADS) as executor:
        for url in urls:
            filename = get_filename_from_url(url)
            executor.submit(download_file, url, filename)

    print("✅ All downloads completed.")

if __name__ == '__main__':
    main()
