import json
import os
import re


class OWASPProcess:
    def __init__(self, input_path, output_path):
        self.input_path = input_path
        self.output_path = output_path
        self.all_components = set()
        self.dependencies = set()


    def component_process(self):
        if os.path.exists(self.input_path):
            with open(self.input_path, 'r',encoding="UTF-8") as json_file:
                data = json.load(json_file)

            dependencies = data.get('dependencies', [])
            if len(dependencies) == 0:
                print("dependencies ==0")
            for dependency in dependencies:
                group_c = "null"
                name_c = "null"
                version_c = "null"
                if "packages" in dependency:
                    packageIds = dependency.get("packages",[])
                    list_gav = set()
                    for packageId in packageIds:
                        old = group_c + name_c + version_c
                        id = packageId.get("id", "")
                        if "maven" in id:
                            group_c = id.split("/")[1]
                            name_c = id.split("/")[2].split("@")[0]
                            version_c = id.split("/")[2].split("@")[1]
                            list_gav.add(group_c+":"+name_c+":"+version_c)
                    save_str ="OR"
                    if len(list_gav) == 1 :
                        save_str = list(list_gav)[0]
                    else:
                        for line in list_gav:
                            save_str = save_str+"@"+line
                    self.all_components.add(save_str.lower())

                else:
                    fileName = dependency.get("fileName", "")
                    evidenceCollected = dependency.get("evidenceCollected",{})
                    end_list = []
                    vendorEvidence = evidenceCollected.get("vendorEvidence",[])
                    productEvidence = evidenceCollected.get("productEvidence",[])
                    versionEvidence = evidenceCollected.get("versionEvidence",[])
                    end_list.extend(vendorEvidence)
                    end_list.extend(productEvidence)
                    end_list.extend(versionEvidence)
                    for item in end_list:
                        name = item.get("name","")
                        value = item.get("value","")
                        if name != "" and value !="":
                            if name =="groupid":
                                if group_c !="null" and group_c != value:
                                    group_c =group_c
                                else:
                                    group_c = value
                            if name =="artifactid":
                                if name_c !="null" and name_c != value:
                                    if value in fileName:
                                        name_c = value
                                    # print("2")
                                else:
                                    name_c = value
                            if name =="version":
                                if version_c !="null" and version_c != value:
                                    if value in fileName:
                                        version_c = value
                                    # print("2")
                                else:
                                    version_c = value

                    if name_c == "null" and version_c=="null" and group_c =="null":
                        fileName =dependency.get("fileName","")
                        file_c = fileName.split(":")[-1].strip()
                        if ".jar" in file_c:
                            name_c = file_c.rstrip(".jar")
                        if ".war" in file_c:
                            name_c = file_c.rstrip(".war")
                        if ".ear" in file_c:
                            name_c = file_c.rstrip(".ear")
                    if name_c == "null"  and group_c == "null":
                        for item in end_list:
                            name = item.get("name", "")
                            value = item.get("value", "")
                            if name =="name":
                                name_c = value
                    if len(fileName.split(":"))>1:
                        if ".jar" in fileName.split(":")[-2] or ".war" in fileName.split(":")[-2] or ".ear" in fileName.split(":")[-2]:
                            file_m = fileName.split(":")[-2]
                            if ".jar" in file_m:
                                name_c = file_m.rstrip(".jar")
                            if ".war" in file_m:
                                name_c = file_m.rstrip(".war")
                            if ".ear" in file_m:
                                name_c = file_m.rstrip(".ear")
                        self.all_components.add("null:" + name_c.lower() + ":null" )
                    self.all_components.add(group_c.lower()+":"+name_c.lower()+":"+version_c.lower())
    def component_dependency(self):
        if os.path.exists(self.input_path):
            with open(self.input_path, 'r',encoding="UTF-8") as json_file:
                data = json.load(json_file)

            mapping_dict = {}
            dependencies = data.get('dependencies', [])

            for dependency in dependencies:
                spdxid = dependency.get('fileName', "null")
                if ".js" in spdxid.split(":")[-1]:
                    continue
                group_c = "null"
                name_c = "null"
                version_c = "null"
                if "packages" in dependency:
                    fileName = dependency.get('fileName', "null")
                    fileName =re.sub(r'/([^)]*/)', '', fileName)
                    packageIds = dependency.get("packages",[])
                    list_gav = set()
                    for packageId in packageIds:
                        old = group_c + name_c + version_c
                        id = packageId.get("id", "")
                        if "maven" in id:
                            group_c = id.split("/")[1]
                            name_c = id.split("/")[2].split("@")[0]
                            version_c = id.split("/")[2].split("@")[1]
                            list_gav.add(group_c+":"+name_c+":"+version_c)
                    save_str ="OR"
                    if len(list_gav) == 1 :
                        save_str = list(list_gav)[0]
                    else:
                        for line in list_gav:
                            save_str = save_str+"@"+line
                    mapping_dict[fileName.split(":")[-1].strip()]=save_str
                else:
                    fileName = dependency.get("fileName", "")
                    fileName =re.sub(r'/([^)]*/)', '', fileName)
                    evidenceCollected = dependency.get("evidenceCollected",{})
                    end_list = []
                    vendorEvidence = evidenceCollected.get("vendorEvidence",[])
                    productEvidence = evidenceCollected.get("productEvidence",[])
                    versionEvidence = evidenceCollected.get("versionEvidence",[])
                    end_list.extend(vendorEvidence)
                    end_list.extend(productEvidence)
                    end_list.extend(versionEvidence)
                    for item in end_list:
                        name = item.get("name","")
                        value = item.get("value","")
                        if name != "" and value !="":
                            if name =="groupid":
                                if group_c !="null" and group_c != value:
                                    group_c =group_c
                                else:
                                    group_c = value
                            if name =="artifactid":
                                if name_c !="null" and name_c != value:
                                    if value in fileName:
                                        name_c = value
                                    # print("2")
                                else:
                                    name_c = value
                            if name =="version":
                                if version_c !="null" and version_c != value:
                                    if value in fileName:
                                        version_c = value
                                    # print("2")
                                else:
                                    version_c = value
                    if name_c == "null" and version_c=="null" and group_c =="null":
                        fileName =dependency.get("fileName","")
                        file_c = fileName.split(":")[-1].strip()
                        if ".jar" in file_c:
                            name_c = file_c.rstrip(".jar")
                            mapping_dict[file_c] = group_c + ":" + name_c + ":" + version_c
                        if ".war" in file_c:
                            name_c = file_c.rstrip(".war")
                            mapping_dict[file_c] = group_c + ":" + name_c + ":" + version_c
                        if ".ear" in file_c:
                            name_c = file_c.rstrip(".ear")
                            mapping_dict[file_c] = group_c + ":" + name_c + ":" + version_c
                    elif name_c == "null"  and group_c == "null":
                        file_c = fileName.split(":")[-1].strip()
                        for item in end_list:
                            name = item.get("name", "")
                            value = item.get("value", "")
                            if name =="name":
                                name_c = value
                        mapping_dict[file_c] = group_c + ":" + name_c + ":" + version_c
            for dependency in dependencies:
                fileName = dependency.get('fileName', "null")
                parts = re.sub(r'/([^)]*/)', '', fileName).split(":")
                if len(parts) == 1:
                    if parts[-1] in mapping_dict :
                        child = parts[-1]
                        self.dependencies.add("project:version, "+mapping_dict[child.strip()].lower())

                if len(parts)>1:
                    father = parts[-2]
                    child = parts[-1]
                    if father in mapping_dict and child in mapping_dict:
                        self.dependencies.add(mapping_dict[parts[-2].strip()].lower()+", "+mapping_dict[parts[-1].strip()].lower())
        self.save_to_tree()



    def save_to_file(self):
        num = len(self.all_components)
        if "null:null:null" in self.all_components:
            num = num-1
        output_file_path = f"{self.output_path}/owasp-out-{num}-compare.txt"
        with open(output_file_path, 'w') as output_file:
            for processed_data in self.all_components:
                if processed_data == "null:null:null":
                    continue
                output_file.write("%s\n" % processed_data.lower())

    def save_to_tree(self):

        data_dict = {
            "dependencies": list(self.dependencies)
        }
        with open(self.output_path+'/owasop-data.json', 'w',newline='', encoding='utf-8') as json_file:
            json.dump(data_dict, json_file,indent=4,ensure_ascii=False)
