import re


def clean_text(text):
    """
    Clean and normalize scraped text by:
    - Removing HTML tags
    - Removing URLs
    - Removing special characters
    - Removing extra spaces
    - Normalizing whitespace

    Parameters:
        text (str): Raw scraped HTML/text

    Returns:
        str: Cleaned, readable plain text
    """

    # -------------------------------
    # 1. REMOVE HTML TAGS (e.g <div>, <p>, <span>)
    # -------------------------------
    text = re.sub(r"<[^>]*?>", "", text)

    # -------------------------------
    # 2. REMOVE ALL URL LINKS
    #    Matches both http:// and https:// patterns
    # -------------------------------
    text = re.sub(
        r"http[s]?://(?:[a-zA-Z]|[0-9]|[$-_@.&+]|[!*\\(\\),]|(?:%[0-9a-fA-F]{2}))+",
        "",
        text,
    )

    # -------------------------------
    # 3. REMOVE SPECIAL CHARACTERS
    #    Keeps only alphabets, numbers, and spaces
    # -------------------------------
    text = re.sub(r"[^a-zA-Z0-9 ]", "", text)

    # -------------------------------
    # 4. REMOVE EXTRA SPACES (2+ spaces → 1 space)
    # -------------------------------
    text = re.sub(r"\s{2,}", " ", text)

    # -------------------------------
    # 5. TRIM LEADING AND TRAILING SPACES
    # -------------------------------
    text = text.strip()

    # -------------------------------
    # 6. NORMALIZE ANY REMAINING WEIRD SPACING
    #    Example: "hello     world" → "hello world"
    # -------------------------------
    text = " ".join(text.split())

    return text
