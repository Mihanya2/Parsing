import requests
from lxml import etree
import codecs

#prefixURL = "https://www.work.ua/jobs-odesa/?page="
prefixURL = "https://www.work.ua/jobs-kyiv/?page="
fout = codecs.open('work_ua.csv','w','utf-8')
parser = etree.HTMLParser()

for i in range(1,924):
   URL = prefixURL + str(i)
   #Read dates from page
   flag = True
   while flag:
      response = requests.get(URL)
      try:
        text = response.text
        flag = False
      except Exception:
        flag = True
   start = text.find('<div class="card card-hover card-visited wordwrap job-link')
   finish = text.find('<nav>')
   text = text[start : finish]
   tree = etree.XML(text, parser)
   for child in tree[0]:
     if child.tag == 'a':
         tree[0].remove(child)
     if child.tag == 'script':
         tree[0].remove(child)
     if child.tag == 'link':
         tree[0].remove(child)
     if child.tag == 'div' and child.get("class")=="card":
         tree[0].remove(child)
   for child in tree[0]:
       v_href  = ''
       v_name  = ''
       v_money = ''
       v_firm  = ''
       v_desc  = ''
       for gchild in child:
           if gchild.tag == "h2":
               v = gchild[0]
               v_href = "https://www.work.ua"+v.get("href")
               v_name = v.text
           elif gchild.tag == "div" and len(gchild.keys())==0:
               v = gchild[0]
               v_money = v.text
           elif gchild.tag == "img":
               v_firm = gchild.get("alt")
           elif gchild.tag == "p":
               v_desc = gchild.text.strip()  
               
       fout.write(v_href+"|"+v_name+"|"+v_money+"|"+v_firm+"|"+v_desc+"\n")
   print(i)
fout.close()
