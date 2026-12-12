# Post Title Saver

A small command-line Python program that fetches a post from an online API and saves its ID and title to a text file.

This is a learning project, built to practice working with APIs, file handling, and error handling in Python.

## Features

- Fetch any post (number 1 to 100) from the JSONPlaceholder API
- Save the post ID and title to `titles.txt`, one per line
- Prevent saving the same post twice
- Show all saved titles
- Handle invalid input, network errors, and slow responses without crashing

## How to run

1. Install Python 3.
2. Install the required library:
   ```
   pip install requests
   ```
3. Run the program:
   ```
   python post_title_saver.py
   ```

## Menu

```
1. Fetch and Save a Post Title
2. Show Saved Titles
3. Exit
```

## Example saved file (`titles.txt`)

```
1 - sunt aut facere repellat provident occaecati
5 - nesciunt quas odio
```

## API used

[JSONPlaceholder](https://jsonplaceholder.typicode.com/): a free fake API for testing. No API key needed.

## What I practiced

- `requests` library (GET requests, `timeout`, `raise_for_status()`)
- Reading JSON responses
- Reading and writing text files
- `try/except` and input validation
- Splitting code into small functions
