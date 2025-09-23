# Multi-threaded File Downloader

## Project Overview
This Python project is a multi-threaded file downloader that downloads files from a list of URLs concurrently. It uses `ThreadPoolExecutor` to download multiple files at the same time, speeding up the overall download process.

## Features
- Multi-threaded downloading using `concurrent.futures.ThreadPoolExecutor`.
- Progress bar for each file download with `tqdm`.
- Automatic filename extraction from URL.
- Error handling with multiple retry attempts.
- Skips URLs that return HTML instead of downloadable files.
- Downloads are saved inside a dedicated `downloads` folder.

## Requirements
- Python 3.x
- Python packages:
  - `requests`
  - `tqdm`

Install required packages via pip:

bash


pip install requests tqdm


-- How to Use
Create a text file named urls.txt in the project directory.
Add one URL per line in the urls.txt file.
Run the main Python script:

python your_script_name.py

Downloaded files will be saved in the downloads/ folder.

Example urls.txt Content
https://filesamples.com/samples/document/txt/sample1.txt
https://example-files.online-convert.com/raster%20image/png/example_small.png
https://people.sc.fsu.edu/~jburkardt/data/csv/airtravel.csv
https://cdn-icons-png.flaticon.com/512/226/226777.png

--Project Structure
project_root/
│
├── downloader.py        # Contains functions for downloading files
├── main_script.py       # Main script managing threading and execution
├── urls.txt             # Text file containing URLs to download
└── downloads/           # Folder where downloaded files are saved

Author

[Uttam Boda]
