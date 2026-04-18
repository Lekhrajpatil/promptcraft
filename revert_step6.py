import re

file_path = "index.html"

with open(file_path, "r", encoding="utf-8") as f:
    content = f.read()

# 1. Remove CSS block from "/* ================== GLOBAL & POLISH ================== */" to just before "body {"
css_start = content.find("/* ================== GLOBAL & POLISH ================== */")
css_end = content.find("body {", css_start)
if css_start != -1 and css_end != -1:
    # Keep the root variables, which are needed
    root_start = content.find(":root {", css_start)
    root_end = content.find("}", root_start) + 1
    
    # We want to remove everything between root_end and body {
    content = content[:root_end] + "\n\n        * {\n            margin: 0;\n            padding: 0;\n            box-sizing: border-box;\n        }\n\n        " + content[css_end:]

# Remove cursor: none
content = re.sub(r'\s*cursor:\s*none;', '', content)
content = re.sub(r'\s*@media \(max-width: 1024px\) \{\s*body \{ cursor: auto; \}\s*\}', '', content)

# 2. Remove HTML blocks at the start of body
html_rem_start = content.find('<div id="scroll-progress"></div>')
html_rem_end = content.find('<canvas id="networkCanvas"></canvas>')
if html_rem_start != -1 and html_rem_end != -1:
    content = content[:html_rem_start] + content[html_rem_end:]

# 3. Remove Footer
footer_start = content.find('<footer class="main-footer">')
footer_end = content.find('</footer>', footer_start)
if footer_start != -1 and footer_end != -1:
    content = content[:footer_start] + content[footer_end + len('</footer>'):]

# 4. Remove Confetti canvas
confetti_canvas = content.find('<canvas id="confetti-canvas"></canvas>')
if confetti_canvas != -1:
    content = content[:confetti_canvas] + content[confetti_canvas + len('<canvas id="confetti-canvas"></canvas>'):]

# 5. Remove Confetti JS
confetti_js_start = content.find('// Confetti')
confetti_js_end = content.find('// 1. Navbar Scroll Effect')
if confetti_js_start != -1 and confetti_js_end != -1:
    content = content[:confetti_js_start] + content[confetti_js_end:]

# 6. Remove triggerFullConfetti and triggerConfetti calls
content = re.sub(r'if\(normalizedScore >= 90\) triggerFullConfetti\(\);', '', content)
content = re.sub(r'triggerConfetti\(\);', '', content)

with open(file_path, "w", encoding="utf-8") as f:
    f.write(content)

print("Reverted UI polish features successfully.")
