from enum import Enum

from htmlnode import HTMLNode,LeafNode,ParentNode

from the_end_of_it_all import text_to_textnodes

from textnode import text_node_to_html_node
def markdown_to_blocks(markdown):
	brick=[]
	md=markdown.split("\n\n")
	for line in md:
		brick.append(line.strip())
	return brick
class Block_Type(Enum):
	PARA="paragraph"
	HEAD="heading"
	CODE="code"
	QUOT="quote"
	UNLST="unordered list"
	ORLST="ordered list"
def block_to_block_type(markdown):
	if markdown.startswith(("# ","## ","### ","#### ","##### ","###### ")):
		return Block_Type.HEAD
	elif markdown.startswith("```\n") and markdown.endswith("```"):
		return Block_Type.CODE
	elif markdown.startswith((">","> ")):
		return Block_Type.QUOT
	elif markdown.startswith("- "):
		return Block_Type.UNLST
	elif markdown.startswith("1. "):
		md=markdown.split("\n")
		for i in range(0,len(md)):
			if md[i].startswith(f"{i+1}. "):
				continue
			else:
				return Block_Type.PARA
		return Block_Type.ORLST
	else:
		return Block_Type.PARA
def markdown_to_html_node(markdown):
	brick=markdown_to_blocks(markdown)
	bricks_n_blocks=[]
	for block in brick:
		if block.strip()=="":
			continue
		rinitry=block_to_block_type(block)
		if rinitry==Block_Type.PARA:
			lines = block.split("\n")
			cleaned_lines = []
			for line in lines:
				cleaned_lines.append(line.strip())
			paragraph_text = " ".join(cleaned_lines)
			bricks_n_blocks.append(ParentNode("p",text_to_children(paragraph_text)))
		elif rinitry==Block_Type.HEAD:
			count=0
			for char in block:
				if char=="#":
					count+=1
				else:
					break
			tencelled=block[count+1:]
			bricks_n_blocks.append(ParentNode(f"h{count}",text_to_children(tencelled)))
		elif rinitry==Block_Type.CODE:
			smellcelled=block[4:-3]
			bricks_n_blocks.append(ParentNode("pre",[LeafNode("code",smellcelled)]))
		elif rinitry==Block_Type.QUOT:
			nine=block.split("\n")
			greedcelled=""
			for line in nine:
				grav=line[2:]
				if greedcelled=="":
					greedcelled+=grav
				else:
					greedcelled+=f"\n{grav}"
			bricks_n_blocks.append(ParentNode("blockquote",text_to_children(greedcelled)))
		elif rinitry==Block_Type.UNLST:
			r=block.split("\n")
			ten=[]
			for line in r:
				ten.append(ParentNode("li",text_to_children(line[2:])))
			bricks_n_blocks.append(ParentNode("ul",ten))
		else:
			r=block.split("\n")
			ten=[]
			for line in r:
				lime=line.split(" ",1)
				ten.append(ParentNode("li",text_to_children(lime[1])))
			bricks_n_blocks.append(ParentNode("ol",ten))
	return ParentNode("div",bricks_n_blocks)
def text_to_children(text):
	text_nodes = text_to_textnodes(text)
	children = []
	for text_node in text_nodes:
		children.append(text_node_to_html_node(text_node))
	return children
