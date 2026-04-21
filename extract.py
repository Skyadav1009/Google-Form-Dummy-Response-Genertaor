import urllib.request, re, json
html = urllib.request.urlopen('https://docs.google.com/forms/d/e/1FAIpQLSfrRG0XYy8y35W-RzNk6NEzS8hKB3EO8zh4pzJNiZxOzSKnrA/viewform').read().decode('utf-8')
m = re.search(r'var FB_PUBLIC_LOAD_DATA_ = (\[.*?\]);', html, re.S)
data = json.loads(m.group(1))

for item in data[1][1]:
    if item[4] and len(item[4]) > 0:
        entry = item[4][0]
        entry_id = entry[0]
        options = []
        if len(entry) > 1 and entry[1]:
            for opt in entry[1]:
                options.append(opt[0] if len(opt) > 0 else '')
        print(f'{item[1]} -> entry.{entry_id} -> {options}')
