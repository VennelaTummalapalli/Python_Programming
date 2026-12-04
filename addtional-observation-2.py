import re
def search_file(filename):
    pattern = r'\b(?:\d{1,3}\.){3}\d{1,3}\b|https?://\S+'
    with open(filename, 'r') as file:
        for line in file:
            result = re.findall(pattern, line)
            for match in result:
                print(match)
# Function call
search_file("data.txt")
