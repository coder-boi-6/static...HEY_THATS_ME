from the_end_of_it_all import text_to_textnodes

import unittest

from textnode import TextNode,TextType
class TestTheEnd(unittest.TestCase):
	def test_big_boom(self):
		self.assertListEqual(text_to_textnodes("This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"),[TextNode("This is ", TextType.TEXT),TextNode("text", TextType.BOLD),TextNode(" with an ", TextType.TEXT),TextNode("italic", TextType.ITALIC),TextNode(" word and a ", TextType.TEXT),TextNode("code block", TextType.CODE),TextNode(" and an ", TextType.TEXT),TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),TextNode(" and a ", TextType.TEXT),TextNode("link", TextType.LINK, "https://boot.dev")])
	def test_plain_boring(self):
		self.assertListEqual(text_to_textnodes("plain boring"),[TextNode("plain boring",TextType.TEXT)])
