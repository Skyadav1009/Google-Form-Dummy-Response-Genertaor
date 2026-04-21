import urllib.request, re, json
from flask import Flask, request, jsonify, render_template

app = Flask(__name__)

def smart_fix_google_form_url(raw_url):
    """
    A smart parser that acts as our "AI" algorithm to automatically fix and reconstruct
    broken Google Form URLs by extracting the unique ID regardless of formatting, extra text, or tracking parameters.
    """
    # Look for the long Google Form ID (typically 40-90 alphanumeric characters/dashes/underscores)
    match_e = re.search(r'/d/e/([a-zA-Z0-9_-]{40,})', raw_url)
    if match_e:
        return f"https://docs.google.com/forms/d/e/{match_e.group(1)}/viewform"
        
    match_d = re.search(r'/d/([a-zA-Z0-9_-]{40,})', raw_url)
    if match_d:
        return f"https://docs.google.com/forms/d/{match_d.group(1)}/viewform"
        
    # If they just pasted a messy string with an ID in it somewhere
    match_any = re.search(r'([a-zA-Z0-9_-]{40,})', raw_url)
    if match_any:
        return f"https://docs.google.com/forms/d/e/{match_any.group(1)}/viewform"
        
    # Fallback to the provided URL if no ID is detected
    return raw_url.split("?")[0]

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/api/extract', methods=['POST'])
def extract():
    raw_url = request.json.get('url')
    if not raw_url:
        return jsonify({"error": "URL is required"}), 400
        
    try:
        # Standardize and correct the format automatically
        url = smart_fix_google_form_url(raw_url)
        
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
