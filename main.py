from fetch_news import fetch_news
from scraper import scrape_article
from classifier import classify_companies
from my_summarizer import generate_summary
from storage import save_results


def main():
    """
    Main pipeline with improved error handling and validation.
    """
    print("=" * 60)
    print("Starting News Aggregation Pipeline")
    print("=" * 60)
    
    # Step 1: Fetch news
    print("\n[Step 1] Fetching news articles...")
    articles = fetch_news()
    
    if not articles:
        print("ERROR: No articles fetched")
        return
    
    print("[✓] Fetched {} articles\n".format(len(articles)))
    
    results = []
    seen_titles = set()
    skipped_count = 0

    for idx, article in enumerate(articles, 1):
        print("Processing article {}/{}...".format(idx, len(articles)))
        
        title = article.get("title")
        url = article.get("url")
        published = article.get("publishedAt")

        # Skip duplicates
        if not title or title in seen_titles:
            print("  [SKIP] Duplicate or no title")
            skipped_count += 1
            continue
        
        seen_titles.add(title)

        try:
            # Step 2: Scrape content
            print("  [*] Scraping content...")
            content = scrape_article(url)
            
            if not content or len(content.split()) < 80:
                print("  [SKIP] Insufficient content")
                skipped_count += 1
                continue

            # Step 3: Classify companies
            print("  [*] Classifying companies...")
            companies = classify_companies(content)
            
            if not companies:
                print("  [SKIP] No matching companies")
                skipped_count += 1
                continue

            # Step 4: Summarize
            print("  [*] Generating summary...")
            summary = generate_summary(content)
            
            if not summary:
                print("  [SKIP] Summary generation failed")
                skipped_count += 1
                continue
            
            # Store result
            results.append({
                "title": title,
                "published_date": published,
                "source_url": url,
                "company": ";".join(companies),
                "summary": summary
            })

            # Print result
            print("  [OK] Added to results")
            print("     Title: {}...".format(title[:60]))
            print("     Companies: {}".format(", ".join(companies)))
            print("     Summary words: {}".format(len(summary.split())))
            print()

        except Exception as e:
            print("  [ERROR] Processing failed: {}".format(e))
            skipped_count += 1
            continue

    # Step 5: Save results
    print("=" * 60)
    print("Pipeline Summary:")
    print("  Total articles: {}".format(len(articles)))
    print("  Successfully processed: {}".format(len(results)))
    print("  Skipped: {}".format(skipped_count))
    print("=" * 60)
    
    if results:
        print("\n[*] Saving results to CSV...")
        save_results(results)
    else:
        print("\n[!] No results to save")


if __name__ == "__main__":
    main()