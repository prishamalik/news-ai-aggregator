import requests
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta

load_dotenv()

API_KEY = os.getenv("GNEWS_API_KEY")

def fetch_news():
    """
    Fetch news with input validation.
    Validates API key and all returned articles.
    """
    if not API_KEY or not API_KEY.strip():
        print("ERROR: GNEWS_API_KEY not found in .env file")
        return []
    
    try:
        seven_days_ago = (datetime.now() - timedelta(days=7)).strftime("%Y-%m-%d")

        url = f"https://gnews.io/api/v4/search?q=Microsoft OR Google OR Apple OR Meta&lang=en&max=10&from={seven_days_ago}&token={API_KEY}"

        response = requests.get(url, timeout=10)
        response.raise_for_status()
        
        data = response.json()
        
        print(f"DEBUG: API Response = {data}")  # Debug to see actual response
        
        # Validate API response structure
        if not data or "articles" not in data:
            print("ERROR: Invalid API response - 'articles' key not found")
            print(f"Response keys: {data.keys() if isinstance(data, dict) else 'Not a dictionary'}")
            return []
        
        # Check status if it exists
        status = data.get("status")
        if status and status != "ok":
            print(f"ERROR: API returned status '{status}'")
            if "error" in data:
                print(f"       Error details: {data.get('error')}")
            return []

        articles = []

        for article in data.get("articles", []):
            if is_valid_article(article):
                articles.append({
                    "title": article.get("title").strip(),
                    "url": article.get("url").strip(),
                    "publishedAt": article.get("publishedAt")
                })
        
        print(f"Fetched {len(articles)} valid articles out of {len(data.get('articles', []))} total")
        return articles
    
    except requests.exceptions.RequestException as e:
        print(f"ERROR: Failed to fetch news: {e}")
        return []
    except ValueError as e:
        print(f"ERROR: Failed to parse API response as JSON: {e}")
        return []
    except Exception as e:
        print(f"ERROR: Unexpected error in fetch_news: {e}")
        import traceback
        traceback.print_exc()
        return []


def is_valid_article(article):
    """
    Validate article has all required fields with valid data.
    """
    if not isinstance(article, dict):
        return False
    
    title = article.get("title")
    url = article.get("url")
    published = article.get("publishedAt")
    
    # Check required fields exist
    if not title or not url or not published:
        return False
    
    # Validate types
    if not isinstance(title, str) or not isinstance(url, str):
        return False
    
    # Validate title length
    if len(title.strip()) < 10:
        return False
    
    # Validate URL format
    if not url.startswith(('http://', 'https://')):
        return False
    
    return True