import requests
from bs4 import BeautifulSoup
import re

def scrape_article(url):
    """
    Scrape article content with validation.
    Filters out junk data (prices, numbers, code).
    """
    if not url or not isinstance(url, str):
        return ""
    
    try:
        # Validate URL format
        if not url.startswith(('http://', 'https://')):
            return ""
        
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        
        response = requests.get(url, timeout=10, headers=headers)
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")
        paragraphs = soup.find_all("p")
        
        if not paragraphs:
            return ""

        text_parts = []
        for p in paragraphs:
            p_text = p.get_text().strip()
            
            # Only add valid article text
            if p_text and is_valid_article_text(p_text):
                text_parts.append(p_text)
        
        text = " ".join(text_parts)
        
        # Ensure minimum content
        if text and len(text.split()) >= 50:
            return text
        else:
            return ""

    except requests.exceptions.RequestException as e:
        print(f"Scraping error for {url}: {e}")
        return ""
    except Exception as e:
        print(f"Error scraping {url}: {e}")
        return ""


def is_valid_article_text(text):
    """
    Check if text is actually article content (not junk).
    Filters out prices, codes, and other non-text data.
    """
    if not text or len(text) < 10:
        return False
    
    # Filter out price lists and numbers
    if re.match(r'^[\$\d.,\s]+$', text):
        return False
    
    # Filter out technical junk and code
    if text.count('$') > 3 or text.count('0x') > 0:
        return False
    
    # Check if it has actual words
    words = re.findall(r'\b[a-zA-Z]+\b', text)
    if len(words) < 5:
        return False
    
    # Filter out long number sequences
    if re.search(r'\d{10,}', text):  # Avoid phone numbers, IDs, etc.
        return False
    
    return True