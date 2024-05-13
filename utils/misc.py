import html


def remove_quot(text):
    return text.replace("&quot;", "")


def remove_html_encoding(text):
    return html.unescape(text)


def clean_text(text):
    cleaned = remove_html_encoding(text)
    cleaned = remove_quot(cleaned)

    return cleaned
