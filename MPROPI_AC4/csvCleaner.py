file = open('./assets/world-data-2023.csv','r',encoding='utf-8')
text = file.read()
file.close
lines = text.split('\n')

cleanText = ""
cleanLine = ""
for line in lines:
    inside_quotes = False
    cleanLine = ""
    for ch in line:
        if ch == '"':
            inside_quotes = not inside_quotes
        elif ch == ',' and inside_quotes:
            cleanLine += ''
        else:
            cleanLine += ch
    cleanText += cleanLine + '\n'

print(cleanText)

file = open('world-data-2023-CLEAN.csv','w',encoding='utf-8')
file.write(cleanText)
file.close()