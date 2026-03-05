# News AI Aggregator

A financial news aggregation system that collects news articles, classifies them by company, scrapes content, and generates AI-powered summaries.

## Overview

This system automates the process of:
- Collecting financial news from publicly available sources
- Classifying and tagging articles with relevant companies
- Scraping full article content
- Generating concise 30-40 word AI summaries
- Organizing and storing the data in CSV format

## Test Set Selected

**Global IT Companies:** Microsoft, Google, Apple, Meta

This project focuses on collecting and organizing news specifically about these four major technology companies.

## Requirements

- Python 3.8+
- API access to GNews

## Installation

### 1. Clone or navigate to the project directory
```bash
cd news-ai-aggregator
```

### 2. Create a virtual environment
```bash
python -m venv venv

# On Windows
venv\Scripts\activate

# On macOS/Linux
source venv/bin/activate
```

### 3. Install dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure environment variables
Create a `.env` file with your API keys:
```
GNEWS_API_KEY=your_gnews_api_key_here
```

Get your free GNews API key from: https://gnews.io/

## Project Structure

```
news-ai-aggregator/
├── main.py              # Main entry point - orchestrates the pipeline
├── fetch_news.py        # Fetches articles from GNews API
├── scraper.py           # Scrapes full article content from URLs
├── classifier.py        # Detects and tags companies in articles
├── summarizer.py        # Generates AI summaries using BART model
├── storage.py           # Saves results to CSV
├── .env                 # Environment configuration (API keys)
├── requirements.txt     # Python dependencies
└── README.md           # This file
```

## How It Works

1. **Fetch News** (`fetch_news.py`)
   - Queries GNews API for articles about Microsoft, Google, Apple, and Meta
   - Returns articles from the last 7 days
   - Fetches up to 10 articles per run

2. **Scrape Content** (`scraper.py`)
   - Extracts full article text from source URLs
   - Uses BeautifulSoup for HTML parsing
   - Handles connection errors gracefully

3. **Classify Companies** (`classifier.py`)
   - Analyzes article content to detect mentioned companies
   - Tags articles with relevant company names
   - Supports multi-tagging (articles can mention multiple companies)

4. **Summarize** (`summarizer.py`)
   - Summaries are generated using Facebook's BART transformer model locally via HuggingFace
   - Generates summaries between 30-40 words
   - Requires transformer library and PyTorch

5. **Store Results** (`storage.py`)
   - Saves processed articles to `news_results.csv`
   - Includes: title, company tags, and summary

## Running the System

### Basic Usage
```bash
python main.py
```

This will:
1. Fetch the latest articles about the 4 companies
2. Scrape content from each article
3. Detect company mentions and classify
4. Generate summaries
5. Save results to `news_results.csv`

### Output

The system generates a CSV file (`news_results.csv`) with the following columns:
- **title**: Article headline
- **company**: Detected company tag(s) from the test set
- **summary**: 30-40 word AI-generated summary

## Output Fields

The system generates a CSV file (`news_results.csv`) with the following columns:
- **title** – Article headline
- **company** – Detected company tag(s) from the test set
- **summary** – 30-40 word AI-generated summary

## Configuration

Edit the following in `main.py` and other files to customize:

**News Query** (in `fetch_news.py`):
```python
query = "Microsoft OR Google OR Apple OR Meta"
```

**Summary Length** (in `summarizer.py`):
```python
max_length=120,
min_length=40,
```

**Number of Articles** (in `fetch_news.py`):
```python
&max=10
```

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| requests | 2.31.0 | HTTP requests for API calls |
| beautifulsoup4 | 4.12.2 | HTML parsing and scraping |
| transformers | 4.35.2 | BART summarization model |
| torch | 2.1.1 | PyTorch for neural models |
| pandas | 2.1.3 | Data manipulation and CSV export |
| python-dotenv | 1.0.0 | Environment variable management |

## Troubleshooting

**No articles returned:**
- Verify your GNews API key is valid
- Check your internet connection
- Ensure the API hasn't hit rate limits

**Summarization too slow:**
- First run downloads the BART model (~1.6 GB)
- Subsequent runs will be faster

**Scraping returns empty content:**
- Some websites may block requests
- Add custom headers or use alternative scraping methods

**"ModuleNotFoundError":**
- Ensure virtual environment is activated
- Run `pip install -r requirements.txt` again

## Future Enhancements

- [ ] Database storage (PostgreSQL/MongoDB)
- [ ] Web UI for searching and filtering
- [ ] Improved company detection with NER
- [ ] Email alerts for breaking news
- [ ] Scheduled automatic collection
- [ ] Multi-language support
- [ ] Sentiment analysis
- [ ] Duplicate detection across sources

## Notes

- Articles that don't mention any of the 4 companies are filtered out
- Duplicate articles (same title) are automatically excluded
- Summary generation requires downloading BART model on first run
- API key is stored in `.env` file (never commit this file)

## License

MIT License

## Author

Bynd Intelligence - AI Engineering Intern Assignment
