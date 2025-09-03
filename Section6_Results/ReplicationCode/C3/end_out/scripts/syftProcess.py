import os
import json

class syftProcessor:
    def __init__(self, input_path,output_file_path):
        self.input_path = input_path
        self.idDict = {}
        self.relation_truples = set()
        self.relationshipTypeDict = {}
        self.processed_infos=set()
        self.version_wrong=[]
        self.output_path=output_file_path
    def process_syft_file(self):
        if  os.path.exists(self.input_path):
            with open(self.input_path, 'r',encoding="utf-8") as json_file:
                data = json.load(json_file)
            
            data_packages = data.get('packages', [])
            for data_package in data_packages:
                version = data_package.get("versionInfo", "null")
                externaIRefs = data_package.get('externalRefs', [])
                reference_referenceLocators = []

                for external_ref in externaIRefs:
                    reference_referenceLocator = external_ref.get('referenceLocator', 'null')
                    reference_referenceLocators.append(reference_referenceLocator)
                    if "cpe:2.3" in reference_referenceLocator or "pkg:npm" in reference_referenceLocator or "pkg:pypi" in reference_referenceLocator or "pkg:nuget" in reference_referenceLocator \
                            or "pkg:golang" in reference_referenceLocator or "pkg:swid" in reference_referenceLocator or "pkg:github" in reference_referenceLocator:
                            continue
                    if len(reference_referenceLocator.split("/")) <3:
                        continue
                    group_out = reference_referenceLocator.split("/")[1]
                    name_out = reference_referenceLocator.split("/")[2].split("@")[0]
                    processed_info = f"{group_out}:{name_out}:{version}"
                    self.processed_infos.add(processed_info)
            file_packages = data.get('files', [])
            for file_package in file_packages:
                file_name = file_package.get("fileName","null")
                if file_name == "null":
                    continue
                if ".jar" in file_name or ".war" in file_name or ".ear" in file_name:
                    name = file_name.split("/")[-1].rstrip(".jar")
                    processed_info = f"null:{name}"
                    self.processed_infos.add(processed_info)

    def process_dependency(self):
        if  os.path.exists(self.input_path):
            with open(self.input_path, 'r', encoding="utf-8") as json_file:
                data = json.load(json_file)
            dict_compnent = {}
            data_packages = data.get('packages', [])
            for data_package in data_packages:
                SPDXID = data_package.get("SPDXID", "null")
                name = data_package.get("name", "null")
                group = data_package.get("supplier","null")
                if group  == "NOASSERTION":
                    group = "null"
                version = data_package.get("versionInfo", "null")
                externaIRefs = data_package.get('externalRefs', [])
                reference_referenceLocators = []
                processed_info_old = "null"
                processed_info ="null"
                if "SPDXRef-DocumentRoot-Directory--" in SPDXID:
                    dict_compnent[SPDXID] = "project:version"
                for external_ref in externaIRefs:
                    reference_referenceLocator = external_ref.get('referenceLocator', 'null')
                    reference_referenceLocators.append(reference_referenceLocator)
                    if "cpe:2.3" in reference_referenceLocator or "pkg:npm" in reference_referenceLocator or "pkg:pypi" in reference_referenceLocator or "pkg:nuget" in reference_referenceLocator \
                            or "pkg:golang" in reference_referenceLocator or "pkg:swid" in reference_referenceLocator or "pkg:github" in reference_referenceLocator:
                        continue
                    if len(reference_referenceLocator.split("/")) <3:
                        continue
                    group_out = reference_referenceLocator.split("/")[1]
                    name_out = reference_referenceLocator.split("/")[2].split("@")[0]
                    processed_info = f"{group_out}:{name_out}:{version}"
                    if processed_info_old !="null":
                        if processed_info != processed_info_old:
                            print(processed_info)
                if processed_info == "null":
                    continue
                dict_compnent[SPDXID]=(processed_info)
            file_packages = data.get('files', [])
            for file_package in file_packages:
                SPDXID = file_package.get("SPDXID", "null")
                file_name = file_package.get("fileName", "null")
                if file_name == "null":
                    continue
                if ".jar" in file_name or ".war" in file_name or ".ear" in file_name:
                    name = file_name.split("/")[-1].rstrip(".jar")
                    processed_info = f"null:{name}"
                    dict_compnent[SPDXID]=(processed_info)
                else:
                    # print(file_name)
                    continue
            data_relationship = data.get('relationships', [])
            for irelation in data_relationship:
                if irelation["relationshipType"] == "OTHER":
                    if irelation["relatedSpdxElement"] in   dict_compnent and irelation["spdxElementId"] in dict_compnent:
                        self.relation_truples.add(dict_compnent[irelation["relatedSpdxElement"]].lower()+", "+ dict_compnent[irelation["spdxElementId"]].lower())
                elif irelation["relationshipType"] == "CONTAINS":
                    if irelation["relatedSpdxElement"] in   dict_compnent and irelation["spdxElementId"] in dict_compnent:
                        self.relation_truples.add(dict_compnent[irelation["spdxElementId"]].lower()+ ", " + dict_compnent[irelation["relatedSpdxElement"]].lower())
                else:
                    if irelation["relatedSpdxElement"] in   dict_compnent and irelation["spdxElementId"] in dict_compnent:
                        self.relation_truples.add(dict_compnent[irelation["spdxElementId"] ].lower()+ ", " + dict_compnent[irelation["relatedSpdxElement"]].lower())
        self.save_to_tree()


    def save_to_file(self):
        num = len(self.processed_infos)
        with open(self.output_path + "/syft-out-" + str(num) + "-compare.txt", 'w') as output_file:
            for processed_info_out in self.processed_infos:
                output_file.write("%s\n" % processed_info_out.lower())

        print("数据已经处理并写入到文件中，一共有" + str(num) + "条数据")
    def save_to_tree(self):
        data_dict = {
            "dependencies": list(self.relation_truples),
        }
        with open(self.output_path+"/syft-data.json", 'w',newline='', encoding='utf-8') as json_file:
            json.dump(data_dict, json_file, indent=4, ensure_ascii=False)

# 示例用法
