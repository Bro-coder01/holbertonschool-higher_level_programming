#!/usr/bin/python3
"""Fetch and process posts from JSONPlaceholder."""
import csv
import requests

URL = "https://jsonplaceholder.typicode.com/posts"


def fetch_and_print_posts():
    """Print the HTTP status and titles of fetched posts."""
    response = requests.get(URL)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        for post in response.json():
            print(post["title"])


def fetch_and_save_posts():
    """Save the fetched posts to a CSV file."""
    response = requests.get(URL)
    if response.status_code == 200:
        fields = ["id", "title", "body"]
        posts = [
            {field: post[field] for field in fields}
            for post in response.json()
        ]
        with open("posts.csv", "w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()
            writer.writerows(posts)
