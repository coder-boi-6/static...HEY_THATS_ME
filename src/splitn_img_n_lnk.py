from textnode import TextType,TextNode

from extr_md_imgs import extract_markdown_images,extract_markdown_links
def split_nodes_image(old_nodes: list[TextNode]) -> list[TextNode]:
	oolong=[]
	for node in old_nodes:
		if node.text_type is not TextType.TEXT:
			oolong.append(node)
		else:
			mahmah=extract_markdown_images(node.text)
			if len(mahmah)==0:
				oolong.append(node)
			else:
				origin=node.text
				for son,nion in mahmah:
					yuiop=origin.split(f"![{son}]({nion})", 1)
					if yuiop[0]!="":
						oolong.append(TextNode(yuiop[0],TextType.TEXT))
					oolong.append(TextNode(son,TextType.IMAGE,nion))
					origin=yuiop[1]
				if origin!="":
						oolong.append(TextNode(origin,TextType.TEXT))
	return oolong
def split_nodes_link(old_nodes: list[TextNode]) -> list[TextNode]:
        oolong=[]
        for node in old_nodes:
                if node.text_type is not TextType.TEXT:
                        oolong.append(node)
                else:
                        mahmah=extract_markdown_links(node.text)
                        if len(mahmah)==0:
                                oolong.append(node)
                        else:
                                origin=node.text
                                for son,nion in mahmah:
                                        yuiop=origin.split(f"[{son}]({nion})", 1)
                                        if yuiop[0]!="":
                                                oolong.append(TextNode(yuiop[0],TextType.TEXT))
                                        oolong.append(TextNode(son,TextType.LINK,nion))
                                        origin=yuiop[1]
                                if origin!="":
                                                oolong.append(TextNode(origin,TextType.TEXT))
        return oolong
