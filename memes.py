memes = []

def add_meme(title, url):
    meme = {"title": title, "url": url}
    memes.append(meme)
    return meme

def list_memes():
    return memes

def delete_meme(title):
    for m in memes:
        if m["title"] == title:
            memes.remove(m)
            return True
    return False

def find_meme(keyword):
    return [m for m in memes if keyword.lower() in m["title"].lower()]

def clear():
    memes.clear()
