import re

with open('examples.html', 'r') as f:
    text = f.read()


    words = re.findall(r'\b\w+\b', text)
    h3_tags = re.findall(r'<h3>(.*?)</h3>', text)
    print(h3_tags)
