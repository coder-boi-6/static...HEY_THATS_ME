from textnode import TextNode,TextType

def split_nodes_delimiter(old_nodes: list[TextNode], delimiter: str, text_type: TextType) -> list[TextNode]:
	dende=[]
	for type in old_nodes:
		if type.text_type is not TextType.TEXT:
			dende.append(type)
			continue
		parts = type.text.split(delimiter)
		if len(parts)%2==0:
			raise Exception('you missed a "delimiter" ig')
		for i in range(0,len(parts)):
			if parts[i]=="":
				continue
			if i%2==0:
				dende.append(TextNode(parts[i],TextType.TEXT))
			else:
				dende.append(TextNode(parts[i],text_type))
	return dende
