import re

def classify_companies(text):
    """
    Detect company mentions with improved pattern matching.
    Avoids false positives and supports multi-tagging.
    """
    if not text or len(text.strip()) == 0:
        return []
    
    text_lower = text.lower()
    detected = []
    
    # Company detection patterns with word boundaries
    companies = {
        "Apple": [
            r"\bapple\b",
            r"\bapple\s+inc",
            r"\bmac\b",
            r"\biphone",
            r"\bipad",
            r"\bios\b",
            r"\bmacos\b",
            r"\bsiri\b"
        ],
        "Google": [
            r"\bgoogle\b",
            r"\balphabet\b",
            r"\bchrome\b",
            r"\bandroid\b",
            r"\bgmail\b",
            r"\byoutube\b",
            r"\bgoogle\s+maps\b",
            r"\bgemini\b"
        ],
        "Microsoft": [
            r"\bmicrosoft\b",
            r"\bwindows\b",
            r"\boffice\s+365\b",
            r"\boffice\b",
            r"\bezure\b",
            r"\bxbox\b",
            r"\bcopilot\b",
            r"\bcortana\b"
        ],
        "Meta": [
            r"\bmeta\b",
            r"\bfacebook\b",
            r"\binstagram\b",
            r"\bwhatsapp\b",
            r"\bmetaverse\b",
            r"\bthreads\b",
            r"\bvirtual\s+reality\b",
            r"\boculus\b"
        ]
    }
    
    # Check each company
    for company, patterns in companies.items():
        for pattern in patterns:
            # Use word boundary for more precise matching
            if re.search(pattern, text_lower):
                if company not in detected:
                    detected.append(company)
                break
    
    return detected