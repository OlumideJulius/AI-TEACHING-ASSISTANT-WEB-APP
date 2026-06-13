





def looks_incomplete(text: str) -> bool:

        return True
    t = text.strip()
    # common "cut" signs: ends mid-word, mid-markdown, or no closing punctuation
    if 
        return True
    if re.search(r"\d+\. \s*\*\*$", t): # like "3. **"
        return True
    if not re.search(r"[.!?]\s*$", t): # no sentence-ending punctuation
     


def complete_answer(question: str, max_rounds: int = 2) -> str: