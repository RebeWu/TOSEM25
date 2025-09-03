import json
import re
import sys
import os
class sbomtoolProcessor:
    def __init__(self, input_path, output_path):
        self.directory_path = input_path
        self.output_file_path = output_path
        self.processed_data=[]
        self.processed_reference_locators=set()
        self.tuple_sbom = set()

    def process_sbomtool_files(self):
        if os.path.exists(self.directory_path):
            with open(self.directory_path, 'r') as input_file:
                input_data = json.load(input_file)
            package_list = input_data.get('packages', {})
            for package_item in package_list:
                external_refs = package_item.get('externalRefs', [])
                reference_locators = []
                data_name = package_item.get('name', 'null')
                data_version = package_item.get("versionInfo", "null")
                for external_ref in external_refs:
                    reference_locator = external_ref.get('referenceLocator', 'null')
                    reference_locators.append(reference_locator)
                    parts = re.split(r'[/@]', reference_locator)
                    if ("cpe:2.3" in parts[0] or "pkg:npm" in parts[0] or "pkg:pypi" in parts[0] or "pkg:nuget" in parts[0] \
                                    or "pkg:golang" in parts[0] or "pkg:swid" in parts[0] or "pkg:github" in parts[0]):
                        flag = "flase"
                        continue
                    if len(parts) < 4:
                        flag = "flase"
                        continue
                    flag = "true"
                if flag == "flase":
                    continue
                processed_reference_locator = f"{parts[1]}:{parts[2]}:{data_version}"
                self.processed_reference_locators.add(processed_reference_locator.lower())

    def process_dependency(self):
        tree_edges = []
        if  os.path.exists(self.directory_path):
            with open(self.directory_path, 'r') as input_file:
                input_data = json.load(input_file)
            package_list = input_data.get('packages', {})
            for package_item in package_list:
                external_refs = package_item.get('externalRefs', [])
                reference_locators = []
                data_name = package_item.get('name', 'null')
                data_version = package_item.get("versionInfo", "null")
                for external_ref in external_refs:
                    reference_locator = external_ref.get('referenceLocator', 'null')
                    reference_locators.append(reference_locator)
                    parts = re.split(r'[/@]', reference_locator)
                    if ("cpe:2.3" in parts[0] or "pkg:npm" in parts[0] or "pkg:pypi" in parts[0] or "pkg:nuget" in parts[0] \
                                    or "pkg:golang" in parts[0] or "pkg:swid" in parts[0] or "pkg:github" in parts[0]):
                        flag = "flase"
                        continue
                    if len(parts) < 4:
                        flag = "flase"
                        continue
                    if not "pkg:maven" == parts[0]:
                        print( "sbomtool "+parts[0])
                    flag = "true"
                if flag == "flase":
                    continue
                processed_reference_locator = f"{parts[1]}:{parts[2]}:{data_version}"
                edge = ("project:version, "+ processed_reference_locator)
                tree_edges.append(edge.lower())

        self.tuple_sbom=set(tree_edges)
        self.save_to_json()

    def save_to_file(self):
        num = len(self.processed_reference_locators)
        with open(self.output_file_path + "/sbomtool-out-" + str(num) + "-compare.txt", 'w') as output_file:
            for processed_locator in self.processed_reference_locators:
                output_file.write("%s\n" % processed_locator.lower())

    def save_to_json(self):
        data_dict = {
            "dependencies": list(self.tuple_sbom)
        }
        with open(self.output_file_path+"/sbom-data.json", 'w', newline='', encoding='utf-8') as json_file:
            json.dump(data_dict, json_file, indent=4, ensure_ascii=False)

