from lxml import etree

root = etree.Element("base")
print(root.tag)

root.append(etree.Element("baby1"))
baby2 = etree.SubElement(root, "baby2")
root.append(etree.Element("baby3"))
baby4 = etree.SubElement(root, "baby4")

print(etree.tostring(root, pretty_print=True).decode('utf-8'))

toy2 = etree.SubElement(baby2, "toy")
baby4.append(etree.Element("toy"))

print(etree.tostring(root, pretty_print=True).decode('utf-8'))

for child in root:
    print(child.tag)
print("---------------")
for child in baby2:
    print(child.tag)
print("---------------")
print(root[1].tag)
print(len(root))

baby2[0].text = "Bear"
baby4[0].text = "Bee"
print("---------------")
print(etree.tostring(root, pretty_print=True).decode('utf-8'))
