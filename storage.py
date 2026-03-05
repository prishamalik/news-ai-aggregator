import pandas as pd
import os


def save_results(results):
    """
    Save results to CSV with input validation.
    Validates all required fields and word counts.
    """
    if not results or not isinstance(results, list):
        print("ERROR: No valid results to save")
        return False
    
    try:
        cleaned_results = []

        for i, r in enumerate(results):
            # Validate result is dictionary
            if not isinstance(r, dict):
                print(f"WARNING: Skipping invalid result at index {i}")
                continue
            
            # Check all required fields
            if not all(key in r for key in ['title', 'published_date', 'source_url', 'company', 'summary']):
                print(f"WARNING: Skipping result {i} - missing required fields")
                continue
            
            # Validate fields are not empty
            if not r['title'] or not r['source_url'] or not r['company'] or not r['summary']:
                print(f"WARNING: Skipping result {i} - empty required field")
                continue
            
            # Validate summary word count
            summary_words = len(r['summary'].split())
            if summary_words < 30 or summary_words > 40:
                print(f"WARNING: Result {i} has {summary_words} words (should be 30-40)")
            
            company = r["company"]
            
            # Ensure company is string
            if isinstance(company, list):
                company = ";".join(company)
            elif not isinstance(company, str):
                company = str(company)

            cleaned_results.append({
                "title": r["title"].strip(),
                "published_date": r["published_date"],
                "source_url": r["source_url"].strip(),
                "company": company.strip(),
                "summary": r["summary"].strip()
            })

        if not cleaned_results:
            print("ERROR: No valid results after cleaning")
            return False
        
        df = pd.DataFrame(cleaned_results)
        
        csv_file = "news_results.csv"
        df.to_csv(csv_file, index=False)
        
        print(f"\n✅ Successfully saved {len(cleaned_results)} results to {csv_file}")
        print(f"   File location: {os.path.abspath(csv_file)}")
        return True
    
    except Exception as e:
        print(f"ERROR: Failed to save results: {e}")
        return False