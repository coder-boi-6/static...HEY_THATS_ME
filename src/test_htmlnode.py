import unittest
from htmlnode import HTMLNode,LeafNode

class HTMLtest(unittest.TestCase):
	def test_values(self):
		node = HTMLNode("p", "Hello World")
		self.assertEqual(node.tag, "p")
		self.assertEqual(node.value, "Hello World")
		self.assertEqual(node.children, None)
		self.assertEqual(node.props, None)
	def test_props_to_html(self):
		node = HTMLNode(
			"a",
			"Click me",
			None,
			{"href": "https://www.google.com", "target": "_blank"}
		)
		expected_output = ' href="https://www.google.com" target="_blank"'
		self.assertEqual(node.props_to_html(), expected_output)
	def test_none_props_to_html(self):
		node=HTMLNode()
		self.assertEqual(node.props_to_html(),"")
	def test_leaf_to_html(self):
		node = LeafNode("p", "Hello, world!")
		self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
	def test_leaf_to_html_notag(self):
		node=LeafNode(None,"Helloe,orldw")
		self.assertEqual(node.to_html(),"Helloe,orldw")
	def test_leaf_to_html_novalue(self):
		node=LeafNode(None,None)
		with self.assertRaises(ValueError):
			node.to_html()
if __name__ == "__main__":
    unittest.main()
