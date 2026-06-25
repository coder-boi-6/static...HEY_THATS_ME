from delimiter9 import split_nodes_delimiter

from splitn_img_n_lnk import split_nodes_image,split_nodes_link

from textnode import TextNode,TextType
def text_to_textnodes(text):
	old_gmail_logo=TextNode(text,TextType.TEXT)
	sonionatorring=split_nodes_delimiter(split_nodes_delimiter(split_nodes_delimiter([old_gmail_logo],"**",TextType.BOLD),"_",TextType.ITALIC),"`",TextType.CODE)
	ring_of_sonion=split_nodes_link(split_nodes_image(sonionatorring))
	return ring_of_sonion
