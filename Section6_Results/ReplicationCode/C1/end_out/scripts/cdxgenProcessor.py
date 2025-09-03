
import json
import os
import json
import sys


class cdxgenProcessor:
    def __init__(self, input_path, output_path):
        self.input_path = input_path
        self.output_path = output_path
        self.relation_triples = set()
        self.all_components=set()

    def process_data(self):
        if os.path.exists(self.input_path):
            with open(self.input_path, 'r',encoding="UTF-8") as json_file:
                data = json.load(json_file)
            data_component1 = data.get('metadata', []).get("component", {})
            name = data_component1.get("name", "null")
            group = data_component1.get("group", "null")
            version = data_component1.get("version", "null")
            processed_item = f"{group}:{name}:{version}"
            self.all_components.add(processed_item.lower())
            data_components = data.get('components', [])
            for data_component in data_components:
                bomref=data_component.get("bom-ref", "null")
                if bomref.split("/")[0] == "pkg:github" or "cpe:2.3" == bomref.split("/")[0] or "pkg:npm" == \
                        bomref.split("/")[0] or "pkg:pypi" == bomref.split("/")[0] or "pkg:nuget" == bomref.split("/")[0] \
                        or "pkg:golang" == bomref.split("/")[0] or "pkg:swid" == bomref.split("/")[0]:
                    continue
                name = data_component.get("name", "null")
                group = data_component.get("group", "null")
                version = data_component.get("version", "null")
                processed_item = f"{group}:{name}:{version}"
                self.all_components.add(processed_item.lower())
        num = len(self.all_components)
        output_file_path = f"{self.output_path}/cdxgen-out-{num}-compare.txt"
        with open(output_file_path, 'w') as output_file:
            for processed_data in self.all_components:
                output_file.write("%s\n" % processed_data)
    def process_dependency(self):
        if not os.path.exists(self.input_path):
            self.save_to_tree()
            return
        with open(self.input_path, 'r',encoding="UTF-8") as json_file:
            data = json.load(json_file)
        mapping_dict = {}
        data_components = data.get('components', [])

        #add dependency
        for data_component in data_components:
            bomref = data_component.get("bom-ref", "null")
            if bomref.split("/")[0] == "pkg:github" or "cpe:2.3" == bomref.split("/")[0] or "pkg:npm" == bomref.split("/")[0] or "pkg:pypi" == bomref.split("/")[0] or "pkg:nuget" == bomref.split("/")[0] \
                                    or "pkg:golang" == bomref.split("/")[0] or "pkg:swid" == bomref.split("/")[0] :
                continue
            dict_data = {}
            name_list = data_component.get("name", "null")
            group_list = data_component.get("group", "null")
            version_list = data_component.get("version", "null")

            name=name_list
            group=group_list
            version=version_list

            mapping_dict[bomref] = f"{group}:{name}:{version}"
        #add main jar
        data_component1 = data.get('metadata', []).get("component", {})
        # dict_data = {}
        name = data_component1.get("name", "null")
        group = data_component1.get("group", "null")

        version = data_component1.get("version", "null")
        bomref1 = data_component1.get("bom-ref", "null")
        mapping_dict[bomref1] = f"{group}:{name}:{version}"


        data_dependencies = data.get('dependencies', [])
        relation_truples = []
        relation_truples.append(("project:version",bomref1))
        for data_dependency in data_dependencies:
            if len(data_dependency["dependsOn"]) != 0:
                if data_dependency["ref"] in mapping_dict:
                    for dependency in data_dependency["dependsOn"]:
                        relation_truples.append((data_dependency["ref"], dependency))
                else:
                    relation_truples.append(("project:version", data_dependency["ref"] ))
                    add_parts=data_dependency["ref"].split("/")
                    mapping_dict[data_dependency["ref"]]=add_parts[-2]+":"+add_parts[-1].split("@")[0]+":"+add_parts[-1].split("@")[1].split("?")[0]
                    for dependency in data_dependency["dependsOn"]:
                        relation_truples.append((data_dependency["ref"], dependency))
        new_set = set()
        for relation_truple in relation_truples:
            if relation_truple[0] =="project:version" :
                new_set.add("project:version, "+mapping_dict[relation_truple[1]].lower())
            elif relation_truple[0] in mapping_dict and relation_truple[1] in mapping_dict:
                new_set.add(mapping_dict[relation_truple[0]].lower()+", "+mapping_dict[relation_truple[1]].lower())
        self.relation_triples=new_set
        self.save_to_tree()

    def save_to_tree(self):
        data_dict = {
            "dependencies": list(self.relation_triples)
        }
        with open(self.output_path +"/cdxgen-data.json", 'w', newline='', encoding='utf-8') as json_file:
            json.dump(data_dict, json_file, indent=4, ensure_ascii=False)


#
#




