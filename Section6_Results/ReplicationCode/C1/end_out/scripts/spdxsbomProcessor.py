import json
import re
import sys
import os
# spdx-sbom树架构
# 将Person作为project
# project-parent pom-jar、package-package
class spdxsbomProcessor:
    def __init__(self, input_path, output_path):
        self.directory_path = input_path
        self.output_file_path = output_path
        self.components=set()
        self.tree_edges = set()

    def process_spdxsbom_files(self):
        tree_components={}
        tree_edges=[]
        if  os.path.exists(self.directory_path):
            with open(self.directory_path, 'r') as input_file:
                input_data = json.load(input_file)

            package_list = input_data.get('packages', {})

            for package_item in package_list:
                downloadLocation = package_item.get('downloadLocation', "null")
                name_info = package_item.get('name', 'null')
                version_info = package_item.get("versionInfo", "null")
                supplier_info = package_item.get("supplier","null")
                spdxid_info=package_item.get("SPDXID","").split(" ")[0]
                if supplier_info =="null":
                    print(spdxid_info)
                    continue

                if supplier_info.split(":")[0]=="Person":
                    #总pom文件
                    group_info=supplier_info.split(":")[1]
                    tree_components[spdxid_info] = group_info+":"+name_info+":"+version_info
                    self.components.add(group_info+":"+name_info+":"+version_info)
                    continue

                if version_info != "null":
                    version_info = version_info.split(" ")[0]
                downloadLocation=downloadLocation.replace("https://","")
                parts=downloadLocation.split("/")
                if len(parts)==5:
                    #标准down语句
                    if parts[-3]=="":
                        group_info = "null"
                    else:
                        group_info=parts[-3]
                    if name_info =="null":
                        if parts[-2]!="":
                            name_info=parts[-2]
                    if version_info=="null":
                        if parts[-1]!="":
                            version_info=parts[-1]
                else:
                    group_info="null"
                if group_info != "null":
                    group_info = group_info.split(" ")[-1]

                component=group_info+":"+name_info+":"+version_info
                self.components.add(component)


    def process_dependency(self):
        tree_components={}
        tree_edges=set()
        if  os.path.exists(self.directory_path):
            with open(self.directory_path, 'r') as input_file:
                input_data = json.load(input_file)

            package_list = input_data.get('packages', {})

            for package_item in package_list:
                downloadLocation = package_item.get('downloadLocation', "null")
                name_info = package_item.get('name', 'null')
                version_info = package_item.get("versionInfo", "null")
                supplier_info = package_item.get("supplier","null")
                spdxid_info=package_item.get("SPDXID","").split(" ")[0]
                if supplier_info =="null":
                    print(spdxid_info)
                    continue

                if supplier_info.split(":")[0]=="Person":
                    #总pom文件
                    group_info=supplier_info.split(":")[1]
                    tree_components[spdxid_info] = group_info+":"+name_info+":"+version_info
                    self.components.add(group_info+":"+name_info+":"+version_info)
                    continue

                if version_info != "null":
                    version_info = version_info.split(" ")[0]
                downloadLocation=downloadLocation.replace("https://","")
                parts=downloadLocation.split("/")
                if len(parts)==5:
                    #标准down语句
                    if parts[-3]=="":
                        group_info = "null"
                    else:
                        group_info=parts[-3]
                    if name_info =="null":
                        if parts[-2]!="":
                            name_info=parts[-2]
                    if version_info=="null":
                        if parts[-1]!="":
                            version_info=parts[-1]
                else:
                    group_info="null"
                if group_info != "null":
                    group_info = group_info.split(" ")[-1]

                component=group_info+":"+name_info+":"+version_info
                #加入对比序列
                tree_components[spdxid_info]=component
            relationship_list=input_data.get('relationships', {})
            for relationship_item in relationship_list:
                spdxElementId_info =relationship_item.get("spdxElementId","").split(" ")[0]
                relatedSpdxElement_info = relationship_item.get("relatedSpdxElement", "").split(" ")[0]
                relationshipType_info=relationship_item.get("relationshipType","")
                if relationshipType_info=="":
                    continue
                elif relationshipType_info=="DESCRIBES":
                    tree_edge = "project:version, "+tree_components[relatedSpdxElement_info]
                    tree_edges.add(tree_edge.lower())
                else:
                    tree_edge = tree_components[spdxElementId_info]+", " + tree_components[relatedSpdxElement_info]
                    tree_edges.add(tree_edge.lower())
        self.tree_edges = tree_edges
        self.save_to_json()

    def save_to_file(self):
        num = len(self.components)
        with open(self.output_file_path + "/spdxsbom-out-" + str(num) + "-compare.txt", 'w') as output_file:
            for processed_locator in self.components:
                output_file.write("%s\n" % processed_locator.lower())
    def save_to_json(self):
        data_dict = {
            "dependencies": list(self.tree_edges)
        }
        with open(self.output_file_path+"/spdxsbom-data.json", 'w', newline='', encoding='utf-8') as json_file:
            json.dump(data_dict, json_file, indent=4, ensure_ascii=False)
