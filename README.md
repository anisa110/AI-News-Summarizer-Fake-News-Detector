AI News Summarizer & Fake News Detector
Project Overview
This project is a web-based application built with Flask that allows users to input a news article URL. It scrapes the article content, summarizes it using NLP models, and detects whether the news is potentially fake using a classification model. The system also includes a fallback for scraping errors and a loading indicator for better user experience.

Features
Scrapes news articles from publicly accessible URLs

Summarizes articles using Hugging Face transformer models

Detects fake news based on text analysis using a classification model

Provides a simple Flask-based web interface with an HTML and CSS frontend

Includes fallback parsing with BeautifulSoup for unsupported URLs

Displays a loading indicator while the analysis is in progress

Project Flow
The user provides a news article URL in the web interface.

The application scrapes the article content using Newspaper3k, with BeautifulSoup fallback if needed.

The article text is passed to the summarization model to generate a concise summary.

The same text is processed by the fake news detection model using chunk-based prediction to handle long content.

Results are displayed on the interface, showing the article summary and classification as real or fake.

Technology Stack
Python

Flask

Hugging Face Transformers (Summarization and Classification)

Newspaper3k

BeautifulSoup4

Torch

Usage
Run the Flask application using python app.py.

Open the application in the browser at http://127.0.0.1:5000/.

Enter a news article URL to analyze and view the results.

Notes
The first run may take extra time due to model downloads from Hugging Face.

Only publicly accessible article links are supported; paywalled or login-required pages may not work.

For long articles, the content is split into chunks for accurate classification.
