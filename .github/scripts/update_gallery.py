import os
import re
import json

EXTS = {'.jpg', '.jpeg', '.png', '.gif', '.webp', '.JPG', '.JPEG', '.PNG', '.GIF', '.WEBP'}

images = sorted([
    f for f in os.listdir('.')
    if os.path.splitext(f)[1] in EXTS
])

arr = json.dumps(images, indent=4, ensure_ascii=False)

with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

new_html = re.sub(
    r'const images = \[.*?\];',
    f'const images = {arr};',
    html,
    flags=re.DOTALL
)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(new_html)

print(f"Gallery updated: {len(images)} images")
for img in images:
    print(f"  {img}")
