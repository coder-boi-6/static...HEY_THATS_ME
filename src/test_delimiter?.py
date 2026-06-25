import unittest

from textnode import TextNode,TextType

from delimiter? import split_nodes_delimiter

class TestDelimiter(unittest.TestCase):
	def test_basic_split(self):
		node=TextNode("it **boldd** is",TextType.TEXT)
		suh=split_nodes_delimiter([node],"**",TextType.BOLD)
		self.assertEqual(len(suh),3)
		for tenkai in range(0,len(suh)):
			if tenkai%2!=0:
				self.assertNotEqual(suh[tenkai].text_type,TextType.TEXT)
			else:
				self.assertEqual(suh[tenkai].text_type,TextType.TEXT)
	def test_nuh_delimiter(self):
		node=TextNode("i am an adult",TextType.TEXT)
		ruh=split_nodes_delimiter([node],"**",TextType.TEXT)
		self.assertEqual(len(ruh),1)
		for intel in ruh:
			self.assertEqual(node.text,intel.text)
	def test_nan_textnode(self):
		node=TextNode("`code`",TextType.CODE)
		puh=split_nodes_delimiter([node],"`",TextType.CODE)
		self.assertEqual(len(puh),1)
		for buss_it_back in puh:
			self.assertEqual(node.text,buss_it_back.text)
			self.assertEqual(buss_it_back.text_type,TextType.CODE)
	def test_missing_the_close(self):
		node=TextNode("_rhode",TextType.TEXT)
		with self.assertRaises(Exception):
			split_nodes_delimiter([node],"_",TextType.ITALIC)
	def test_multiple_delims(self):
		node=TextNode("yuh **i** am an **adult**",TextType.TEXT)
		thesubject=split_nodes_delimiter([node],"**",TextType.BOLD)
		self.assertEqual(len(thesubject), 4)
		for i in range(0,len(thesubject)):
			if i%2==0:
				self.assertIn(thesubject[i].text, ["yuh ", " am an ",""])
				self.assertEqual(thesubject[i].text_type, TextType.TEXT)
			else:
				self.assertIn(thesubject[i].text, ["i", "adult"])
				self.assertEqual(thesubject[i].text_type, TextType.BOLD)
if __name__=="__main__":
	unittest.main()
