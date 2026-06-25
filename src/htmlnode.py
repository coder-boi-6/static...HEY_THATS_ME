class HTMLNode:
	def __init__(self,tag=None,value=None,children=None,props=None):
		self.tag=tag
		self.value=value
		self.children=children
		self.props=props
	def to_html(self):
		raise NotImplementedError
	def props_to_html(self):
		if self.props is None:
			return ""
		tractorbean=""
		for gub in self.props:
			tractorbean+=f' {gub}="{self.props[gub]}"'
		return tractorbean
	def __repr__(self):
		return f"da tag:{self.tag} tuh value:{self.value} duh children:{self.children} ba props: {self.props}"

class LeafNode(HTMLNode):
	def __init__(self,tag,value,props=None):
		super().__init__(tag,value,None,props)
	def to_html(self):
		if self.value==None:
			raise ValueError("ur missin smth cuh")
		if self.tag==None:
			return f"{self.value}"
		else:
			return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"
	def __repr__(self):
		return f"da tag:{self.tag} tuh value:{self.value} ba props: {self.props}"
class ParentNode(HTMLNode):
	def __init__(self,tag,children,props=None):
		super().__init__(tag,None,children,props)
	def to_html(self):
		if self.tag==None:
			raise ValueError("ur missin smth cuh")
		if self.children==None:
			raise ValueError("ur missin out on smth evil cuh")
		aeh=""
		for child in self.children:
			aeh+=child.to_html()
		return f"<{self.tag}{self.props_to_html()}>{aeh}</{self.tag}>" 
