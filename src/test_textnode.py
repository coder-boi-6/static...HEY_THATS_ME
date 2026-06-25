import unittest
from textnode import TextNode, TextType, text_node_to_html_node

class TestTextNode(unittest.TestCase):
	def test_eq(self):
		node = TextNode("This is a text node", TextType.BOLD)
		node2 = TextNode("This is a text node", TextType.BOLD)
		self.assertEqual(node, node2)
	def test_url(self):
		node=TextNode("",TextType.LINK,"")
		node2=TextNode("",TextType.LINK,"?")
		self.assertNotEqual(node,node2)
	def test_text(self):
		node=TextNode("?",TextType.LINK)
		node2=TextNode("",TextType.LINK)
		self.assertNotEqual(node,node2)
	def test_text_type(self):
		node=TextNode("",TextType.LINK)
		node2=TextNode("",TextType.IMAGE)
		self.assertNotEqual(node,node2)
	def test_text(self):
		node = TextNode("This is a text node", TextType.TEXT)
		html_node = text_node_to_html_node(node)
		self.assertEqual(html_node.tag, None)
		self.assertEqual(html_node.value, "This is a text node")
	def test_btext(self):
		node=TextNode("bold?", TextType.BOLD)
		html_node=text_node_to_html_node(node)
		self.assertEqual(html_node.tag,"b")
		self.assertEqual(html_node.value,"bold?")
	def test_ittext(self):
		node=TextNode("italic?", TextType.ITALIC)
		html_node=text_node_to_html_node(node)
		self.assertEqual(html_node.tag,"i")
		self.assertEqual(html_node.value,"italic?")
	def test_codetext(self):
		node=TextNode("code?", TextType.CODE)
		html_node=text_node_to_html_node(node)
		self.assertEqual(html_node.tag,"code")
		self.assertEqual(html_node.value,"code?")
	def test_ltext(self):
		node=TextNode("link?", TextType.LINK, "z?")
		html_node=text_node_to_html_node(node)
		self.assertEqual(html_node.tag,"a")
		self.assertEqual(html_node.value,"link?")
		self.assertEqual(html_node.props, {"href":"z?"})
	def test_imtext(self):
		node=TextNode("image?", TextType.IMAGE, "h?")
		html_node=text_node_to_html_node(node)
		self.assertEqual(html_node.tag,"img")
		self.assertEqual(html_node.value,"")
		self.assertEqual(html_node.props, {"src":"h?","alt":"image?"})
if __name__ == "__main__":
    unittest.main()

