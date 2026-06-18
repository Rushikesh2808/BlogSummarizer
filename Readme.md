# Blog Summarizer using Gemini AI

## Overview

This project is a Python-based Blog Summarizer that generates concise summaries from articles and blog posts using Google's Gemini AI model.

The application supports two input methods:

1. Summarizing articles directly from a URL
2. Summarizing articles from a local text file (`article.txt`)

The generated summary is displayed on the console and saved to `summary.txt`.

---

## Features

* Summarize articles using Gemini AI
* Extract article content automatically from URLs
* Support local text file input
* Save generated summaries to a file
* Interactive command-line interface
* Summary length constrained through prompt instructions

---

## Project Structure

```text
BlogSummarizer/
│
├── Summarizer.py
├── article.txt
├── summary.txt
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/Rushikesh2808/BlogSummarizer.git
cd BlogSummarizer
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Usage

Run the application:

```bash
python Summarizer.py
```

The program will:

1. Ask for your Gemini API Key
2. Let you choose:

   * Article URL
   * Local file (`article.txt`)
3. Generate a summary
4. Save the summary to `summary.txt`

---

## Example Workflow

```text
Enter Gemini API Key: ********

Choose Input Method:
1. Article URL
2. Local File (article.txt)

Enter choice: 1

Enter article URL:
https://example.com/blog

Summary generated successfully.
Summary saved to summary.txt
```

---

## Technologies Used

* Python
* Google Gemini API
* newspaper3k
* Natural Language Processing (LLM-based Summarization)

---

## Approach

1. Obtain article content from a URL or local file.
2. Send the article text to Gemini AI.
3. Generate a concise summary using prompt-based instructions.
4. Display the summary and save it to an output file.

---

## Future Improvements

* PDF article support
* Batch summarization
* Streamlit web interface
* Summary length customization
* Export summaries to PDF

---

## Author

Rushikesh Zanwar
