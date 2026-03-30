import urllib.request, json
url = "https://huggingface.co/api/models/jayn7/Z-Image-Turbo-GGUF/tree/main"
req = urllib.request.Request(url)
with urllib.request.urlopen(req) as response:
    data = json.loads(response.read().decode())
    for item in data:
        if item['path'].endswith('.gguf'):
            print(item['path'])
