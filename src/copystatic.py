import os

import shutil

from htmlnode import HTMLNode

from md_to_block import markdown_to_html_node
def thefunctionthatcopypastes(saemsauce,samedest_nation):
	os.mkdir(samedest_nation)
	sauces=os.listdir(saemsauce)
	for sauce in sauces:
		pathingpath=os.path.join(saemsauce,sauce)
		if os.path.isfile(pathingpath)==True:
			shutil.copy(pathingpath,samedest_nation)
		else:
			dest_path=os.path.join(samedest_nation,sauce)
			thefunctionthatcopypastes(pathingpath,dest_path)
def thefunctionthatdeyeets(sauce,dest_nation):
	if os.path.exists(dest_nation)==True:
		shutil.rmtree(dest_nation)
	thefunctionthatcopypastes(sauce,dest_nation)
def extract_title(markdown):
	md=markdown.split("\n")
	for line in md:
		if line.startswith("# "):
			return line[2:]
	raise Exception("where is he,where is caine?")
def generate_page(from_path,template_path,dest_path,basepath):
	print(f"Generating page from {from_path} to {dest_path} using {template_path}")
	kokusen=open(from_path,"r")
	frompathstuff=kokusen.read()
	kokusen.close()
	fuga=open(template_path,"r")
	temppathstuff=fuga.read()
	fuga.close()
	rah=markdown_to_html_node(frompathstuff)
	zircon=rah.to_html()
	tizir=extract_title(frompathstuff)
	temppathstuff=temppathstuff.replace("{{ Title }}",tizir)
	temppathstuff=temppathstuff.replace("{{ Content }}",zircon)
	temppathstuff=temppathstuff.replace('href="/',f'href="{basepath}')
	temppathstuff=temppathstuff.replace('src="/',f'src="{basepath}')
	plo=os.path.dirname(dest_path)
	os.makedirs(plo,exist_ok=True)
	soul=open(dest_path,"w")
	soul.write(temppathstuff)
	soul.close()
def generate_my_recursive_page(dir_path_content, template_path, dest_dir_path,basepath):
	for filename in os.listdir(dir_path_content):
		from_path = os.path.join(dir_path_content, filename)
		dest_path = os.path.join(dest_dir_path, filename)
		if os.path.isfile(from_path):
			dest_path = dest_path.replace(".md", ".html")
			generate_page(from_path,template_path,dest_path,basepath)
		else:
			generate_my_recursive_page(from_path,template_path,dest_path,basepath)
