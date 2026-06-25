import unittest

from md_to_block import markdown_to_blocks,block_to_block_type,Block_Type,markdown_to_html_node

from htmlnode import HTMLNode
class TestMdtoBlock(unittest.TestCase):
	def test_markdown_to_blocks(self):
		md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
		blocks = markdown_to_blocks(md)
		self.assertEqual(
			blocks,
			[
				"This is **bolded** paragraph",
				"This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
				"- This is a list\n- with items",
			],
		)
class TestBk_to_Bkty(unittest.TestCase):
	def test_PARA(self):
		sus=block_to_block_type("sus")
		self.assertEqual(sus,Block_Type.PARA)
	def test_HEAD(self):
		soos=block_to_block_type("###### i want sum head")
		self.assertEqual(soos,Block_Type.HEAD)
	def test_CODE(self):
		srus=block_to_block_type("```\nim /winning it```")
		self.assertEqual(srus,Block_Type.CODE)
	def test_MEQUOT(self):
		sars2=block_to_block_type(">living on cereal\n>cry in public")
		self.assertEqual(sars2,Block_Type.QUOT)
	def test_UNLST(self):
		swus=block_to_block_type("- mid\n- suavemente")
		self.assertEqual(swus,Block_Type.UNLST)
	def test_ORLST(self):
		sist=block_to_block_type("1. s\n2. u\n3. a\n4. v\n5. e\n6. m\n7. e\n8. n\n9. t\n10. e")
		self.assertEqual(sist,Block_Type.ORLST)
class TestIHATETHISLESSON(unittest.TestCase):
	def test_paragraphs(self):
		md = """
	This is **bolded** paragraph
	text in a p
	tag here

	This is another paragraph with _italic_ text and `code` here

	"""

		node = markdown_to_html_node(md)
		html = node.to_html()
		self.assertEqual(
			html,
			"<div><p>This is <b>bolded</b> paragraph text in a p tag here</p><p>This is another paragraph with <i>italic</i> text and <code>code</code> here</p></div>",
		)

def test_codeblock(self):
		md = """
	```
	This is text that _should_ remain
	the **same** even with inline stuff
	```
	"""

		node = markdown_to_html_node(md)
		html = node.to_html()
		self.assertEqual(
			html,
			"<div><pre><code>This is text that _should_ remain\nthe **same** even with inline stuff\n</code></pre></div>",
		)
