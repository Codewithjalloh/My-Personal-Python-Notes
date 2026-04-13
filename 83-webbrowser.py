"""
webbrowser — Open URLs or HTML in the user’s default browser from a script (handy for quick tools
and local demos).
"""

import webbrowser


def search_on_search_engine(query: str, search_engine: str):
    # Map engine key to URL template with {} for the query
    search_engines = {
        'google': 'https://www.google.com/search?q={}',
        'yahoo': 'https://search.yahoo.com/search?p={}',
        'bing': 'https://www.bing.com/search?q={}'
    }

    if search_engine not in search_engines:
        print("Unsupported search engine:", search_engine)
        return

    # Insert query into URL (should be percent-encoded for production)
    search_url = search_engines[search_engine].format(query)

    # Open default browser
    webbrowser.open(search_url)


search_on_search_engine("Python programming", 'google')
search_on_search_engine("Java programming", 'bing')
