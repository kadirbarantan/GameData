import os
import re

directory = r"c:\Users\Kadir Baran TAN\Desktop\GameData\dist\pages"

# Regex patterns for the comments to remove
patterns = [
    # HTML comments (AdminLTE specific and general English ones)
    (r'<!--\s*begin::.*?-->', re.IGNORECASE | re.DOTALL),
    (r'<!--\s*end::.*?-->', re.IGNORECASE | re.DOTALL),
    (r'<!--.*?(Third Party|Required|apexcharts|OPTIONAL|Script|Body|Head|Primary Meta Tags|Fonts|App Wrapper|Header|Sidebar).*?-->', re.IGNORECASE | re.DOTALL),
    
    # JS/Regex comments (English)
    (r'//\s*NOTICE.*?$', re.IGNORECASE | re.MULTILINE),
    (r'//\s*IT\'S ALL.*?$', re.IGNORECASE | re.MULTILINE),
    (r'//\s*\+.*?$', re.IGNORECASE | re.MULTILINE),
    (r'/\*\s*apexcharts.*?\*/', re.IGNORECASE | re.DOTALL),
    (r'//\s*-.*?CHART.*?$', re.IGNORECASE | re.MULTILINE),
    (r'//\s*Wait\s+\d+\s+seconds.*?$', re.IGNORECASE | re.MULTILINE),
]

def remove_comments():
    for root, dirs, files in os.walk(directory):
        for filename in files:
            if filename.endswith(".html"):
                filepath = os.path.join(root, filename)
                with open(filepath, 'r', encoding='utf-8') as f:
                    content = f.read()
                
                original_content = content
                for pattern, flags in patterns:
                    content = re.sub(pattern, '', content, flags=flags)
                
                if content != original_content:
                    # Clean up multiple blank lines left by removing comments
                    content = re.sub(r'\n\s*\n\s*\n', '\n\n', content)
                    with open(filepath, 'w', encoding='utf-8') as f:
                        f.write(content)
                    print(f"Processed {filepath}")

if __name__ == "__main__":
    remove_comments()
