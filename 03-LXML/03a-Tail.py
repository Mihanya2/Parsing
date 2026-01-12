from lxml import etree

#<body> Text may be <b>bold</b> or <i>italic</i>, for example...</body>
body = etree.Element("body")
body.text = " Text may be "
bold = etree.SubElement(body, "b")
bold.text = "bold"
bold.tail = " or "
ital = etree.SubElement(body, "i")
ital.text = "italic"
ital.tail = ", for example..."

print(etree.tostring(body, pretty_print=True).decode("utf-8"))

#<body> Text may be <b><i>bold and italic</i></b> or <i>italic</i> simple</body>
