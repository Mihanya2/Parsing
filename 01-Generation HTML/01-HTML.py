from random import randrange
surname = []
f = open('surname.txt','r', encoding='utf8')
for row in f:
    if row[-1] != '\n':
        surname.append(row)
    else:
        surname.append(row[:-1])
f.close()
#print(surname)
header = '''<!DOCTYPE html>
<html>
<head>
  <meta charset="utf-8">
  <title>Lottery</title>
</head>
<body>'''
footer = '''</body>
</html>'''
theader = '''<table border="1">
     <caption>Таблица</caption>
   <tr>
      <th>Люди</th>
      <th>Деньги</th>
    </tr>
    '''
f = open('lottery.html','w', encoding='utf8')
f.write(header)
f.write(theader)
for name in surname:
    f.write('<tr><td>')
    f.write(name)
    f.write('</td><td>')
    f.write(str(randrange(100,1000)))
    f.write('</td></tr>')
f.write('</table>')
f.write(footer)
f.close()

