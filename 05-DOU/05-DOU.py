from lxml import etree
import codecs

f = codecs.open('jobs.dou.ua.xml','r','utf-8')
text = ''
for line in f:
    text += line
f.close()

text = text.replace('&lt;','<')
text = text.replace('&gt;','>')

start = text.find('<item>')
finish = text.find('</chanel>')
text = text[start : finish]

parser = etree.HTMLParser()
tree = etree.XML(text, parser)
fout = codecs.open('dou_ua.csv','w','utf-8')

for child in tree[0]:
   v_title = ''
   v_link  = ''
   v_time  = ''
   for gchild in child:
       if gchild.tag == 'title':
           v_title = gchild.text
       elif gchild.tag == 'guid':
           finish = gchild.text.find('?')
           v_link = gchild.text[:finish]
       elif gchild.tag == 'pubdate':
           v_time = gchild.text
       elif gchild.tag == 'description':
            print(etree.tostring(gchild[0][0]))
   #print(v_title, v_link, v_time)

fout.close()

