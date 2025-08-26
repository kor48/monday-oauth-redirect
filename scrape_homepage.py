#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
A script to scrape the homepage of open-meteo.com for its headings.
"""

import requests
from bs4 import BeautifulSoup

def scrape_main_headings(url):
    """
    Fetches the HTML of a URL and scrapes all <h2> headings.
    """
    try:
        print(f"Fetching HTML from {url}...")
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        print("Successfully fetched HTML.")

        print("\nParsing HTML and extracting <h2> headings...")
        soup = BeautifulSoup(response.content, 'html.parser')
        headings = soup.find_all('h2')

        if not headings:
            print("No <h2> headings found on the page.")
            return []

        return [h.get_text(strip=True) for h in headings]

    except requests.exceptions.RequestException as e:
        print(f"Error fetching URL: {e}")
        return None

if __name__ == "__main__":
    target_url = "https://open-meteo.com/"
    scraped_headings = scrape_main_headings(target_url)

    if scraped_headings:
        print("\n--- Scraped Headings ---")
        for i, heading in enumerate(scraped_headings, 1):
            print(f"{i}. {heading}")
        print("------------------------")
