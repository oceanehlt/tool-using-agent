"""Toy agent: classify into 'search' or 'template' and run a small tool."""

def classify(text):
    if 'search' in text.lower():
        return 'search'
    return 'template'

def run_tool(category, text):
    if category == 'search':
        return {'tool':'search','result':'no matches'}
    return {'tool':'template','result':'Hello, this is a templated reply.'}

