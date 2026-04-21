import urllib.request, re, json
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/extract', methods=['POST'])
def extract():
    url = request.json.get('url')
    if not url:
        return jsonify({"error": "URL is required"}), 400
        
    try:
        # Ensure the URL is the 'viewform' variant
        url = url.split("?")[0]
        if url.endswith('/formResponse'):
            url = url.replace('/formResponse', '/viewform')
        elif not url.endswith('/viewform'):
            if not url.endswith('/'):
                url += '/'
            url += 'viewform'
            
        req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
        html = urllib.request.urlopen(req).read().decode('utf-8')
        
        m = re.search(r'var FB_PUBLIC_LOAD_DATA_ = (\[.*?\]);', html, re.S)
        if not m:
            return jsonify({"error": "Could not find form data in this URL. Make sure it's a valid Google Form."}), 400
            
        data = json.loads(m.group(1))
        fields = []
        
        for item in data[1][1]:
            if item[4] and len(item[4]) > 0:
                entry = item[4][0]
                entry_id = entry[0]
                options = []
                field_type = "text"
                
                if len(entry) > 1 and entry[1]:
                    for opt in entry[1]:
                        if len(opt) > 0 and opt[0]:
                            options.append(opt[0])
                            
                    if options:
                        field_type = "choice"
                        
                fields.append({
                    'id': f"entry.{entry_id}",
                    'options': options,
                    'name': item[1],
                    'type': field_type
                })
        
        form_action = url.replace('/viewform', '/formResponse')
        return jsonify({"action_url": form_action, "fields": fields})
        
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)
