from lxml import etree

f = open("currency.csv", "r", encoding="utf-8")

root = etree.Element("nbu")
for row in f:
  curr = row[:-1].split(';')
  #print(curr)
  root.append(etree.Element("currency"))
  root[-1].append(etree.Element("code"))
  root[-1][0].text = curr[0]
  root[-1].append(etree.Element("ones"))
  root[-1][1].text = curr[1]
  root[-1].append(etree.Element("name"))
  root[-1][2].text = curr[2]
  root[-1].append(etree.Element("course"))
  root[-1][3].text = curr[3]
f.close()

f = open("currency1.xml", "w")
f.write('<?xml version="1.0"?>\n')
f.write(etree.tostring(root, pretty_print=True).decode('utf-8'))
f.close()

f = open("currency.csv", "r", encoding="utf-8")

root = etree.Element("nbu")
for row in f:
  curr = row[:-1].split(';')
  root.append(etree.Element("currency"))
  root[-1].set("code",  curr[0])
  root[-1].set("ones",  curr[1])
  root[-1].set("name",  curr[2])
  root[-1].set("course",curr[3])
f.close()

f = open("currency2.xml", "w")
f.write('<?xml version="1.0"?>\n')
f.write(etree.tostring(root, pretty_print=True).decode('utf-8'))
f.close()
