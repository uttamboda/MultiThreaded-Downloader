import requests
from tqdm import tqdm
import os
from urllib.parse import urlparse

os.makedirs('downloads', exist_ok=True)

def get_filename_from_url(url):
    return os.path.basename(urlparse(url).path)

def download_file(url, filename, retries=3):
    for attempt in range(retries):
        try:
            response = requests.get(url, stream=True, timeout=10)
            content_type = response.headers.get('Content-Type', '')

            if 'text/html' in content_type:
                print(f"❌ Skipped: {url} returned HTML instead of a file.")
                return

            total = int(response.headers.get('content-length', 0))

            with open(f'downloads/{filename}', 'wb') as file, tqdm(
                desc=filename,
                total=total,
                unit='B',
                unit_scale=True,
                unit_divisor=1024,
            ) as bar:
                for data in response.iter_content(chunk_size=1024):
                    size = file.write(data)
                    bar.update(size)
            return

        except Exception as e:
            print(f"⚠️ Attempt {attempt+1}/{retries} failed for {url}: {e}")

    print(f"❌ Failed to download {url} after {retries} attempts.")
