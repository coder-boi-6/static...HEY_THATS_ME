import os

from textnode import TextNode,TextType

from copystatic import thefunctionthatdeyeets,thefunctionthatcopypastes,generate_page,generate_my_recursive_page

import sys
def main():
	basepath="/"
	if len(sys.argv)>1:
		basepath=sys.argv[1]
	thefunctionthatdeyeets("static","public")
	generate_my_recursive_page("content","template.html","docs",basepath)
main()
