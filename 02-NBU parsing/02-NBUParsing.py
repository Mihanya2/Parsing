import requests

#Create link
URL = 'https://bin.ua/kurs-nbu.html'

#Request on server
flag = True
while flag:
    response = requests.get(URL)
    try:
        text = response.text
        flag = False
    except Exception:
        pass
#Clear dates
head = '<table class="nbu_quotations">'
start = text.find(head)
text = text[start:]

foot = '</table>'
finish = text.find(foot) + len(foot)
text = text[:finish]
course = []
flag = True
while flag:
    if text.find('<tr><td colspan="8"') != -1:
        head = '<tr><td colspan="8"'
        start = text.find(head)
        foot = '</tr>'
        finish = text.find(foot, start)
        text = text[:start] + text[finish + len(foot):]
    elif text.find('<tr>\n<td colspan="2"') != -1:
        head = '<tr>\n<td colspan="2"'
        start = text.find(head)
        foot = '</tr>'
        finish = text.find(foot, start)
        text = text[:start] + text[finish + len(foot):]
    elif text.find('<tr>') != -1:
        start = text.find('<tr>') + len('<tr>')
        finish = text.find('</tr>')
        currency = text[start:finish]
        text = text[finish + len('</tr>'):]
        course.append([])
        for i in range(5):
            start = currency.find('">') + len('">')
            finish = currency.find('</td>')
            if i != 1:                
                data = currency[start:finish]
                data = data.replace('<b>','')
                data = data.replace('</b>','')
                data = data.replace(',','.')
                data = data.strip()
                course[-1].append(data)
            currency = currency[finish + len('</td>'):]
        #print(course[-1])       
    else:
        flag = False
f = open('currency.csv','w', encoding='utf8')
for row in course:
    f.write(row[0]+';'+row[1]+';'+row[2]+';'+row[3]+'\n')
f.close()




