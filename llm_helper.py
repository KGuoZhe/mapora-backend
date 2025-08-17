import os

def expand_keywords(text: str) -> list[str]:
    """
    極簡 fallback：把輸入拆詞後做幾個簡單延伸。
    之後有模型就改成真的 LLM。
    """
    base = [w for w in text.split() if w]
    extra = ["cozy", "quiet", "study", "cheap", "wifi", "outdoor", "coffee"]
    return list(dict.fromkeys(base + extra))  # 去重保序
