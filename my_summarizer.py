import re

def generate_summary(text):
    """
    Generate summary by extracting important sentences.
    No external models required - pure extractive summarization.
    Ensures 30-40 word count.
    """
    if not text or len(text.split()) < 50:
        return ""  # Not enough content
    
    summary = extract_summary_sentences(text)
    return summary


def extract_summary_sentences(text):
    """
    Extract most important sentences from text.
    Uses sentence position and length as scoring criteria.
    """
    # Split into sentences
    sentences = re.split(r'(?<=[.!?])\s+', text)
    sentences = [s.strip() for s in sentences if s.strip()]
    
    if not sentences:
        return ""
    
    # Score sentences
    scored_sentences = []
    for i, sentence in enumerate(sentences):
        words = len(sentence.split())
        
        # Good sentences are 10-50 words
        if words < 5:
            continue  # Too short
        if words > 60:
            continue  # Too long
        
        # Higher score for sentences at the beginning
        position_score = 1 / (i + 1)
        
        # Word count contributes to score (longer is better, up to a point)
        length_score = min(words / 30, 1)  # Normalize around 30 words
        
        overall_score = position_score * length_score
        scored_sentences.append((overall_score, sentence, words))
    
    if not scored_sentences:
        # Fallback: use first few sentences
        summary_words = []
        for sentence in sentences:
            words_list = sentence.split()
            if len(summary_words) + len(words_list) <= 40:
                summary_words.extend(words_list)
            else:
                break
        
        summary = ' '.join(summary_words)
        if summary and not summary.endswith(('.', '!', '?')):
            summary += '.'
        return summary
    
    # Sort by score (highest first)
    scored_sentences.sort(key=lambda x: x[0], reverse=True)
    
    # Select top sentences to reach 30-40 words
    selected_sentences = []
    total_words = 0
    
    for score, sentence, word_count in scored_sentences:
        if total_words + word_count <= 40:
            selected_sentences.append(sentence)
            total_words += word_count
        
        if total_words >= 30:
            break
    
    # If we don't have enough, add more sentences
    if total_words < 30:
        for score, sentence, word_count in scored_sentences:
            if sentence not in selected_sentences:
                selected_sentences.append(sentence)
                total_words += word_count
            
            if total_words >= 30:
                break
    
    if not selected_sentences:
        return ""
    
    # Sort selected sentences by original order (maintain flow)
    selected_with_positions = []
    for i, sentence in enumerate(sentences):
        if sentence in selected_sentences:
            # Find original position
            pos = next((j for j, (_, s, _) in enumerate(scored_sentences) if s == sentence), i)
            selected_with_positions.append((i, sentence))
    
    selected_with_positions.sort(key=lambda x: x[0])  # Sort by original order
    summary = ' '.join([s for _, s in selected_with_positions])
    
    # Ensure proper punctuation
    if summary and not summary.endswith(('.', '!', '?')):
        summary += '.'
    
    # Final trim to 40 words max
    words = summary.split()
    if len(words) > 40:
        # Find last sentence boundary within 40 words
        trimmed = ' '.join(words[:40])
        
        last_period = trimmed.rfind('.')
        if last_period > len(trimmed) * 0.8:
            summary = trimmed[:last_period + 1]
        else:
            last_space = trimmed.rfind(' ')
            summary = trimmed[:last_space] + '.' if last_space > 0 else trimmed + '.'
    
    return summary.strip()