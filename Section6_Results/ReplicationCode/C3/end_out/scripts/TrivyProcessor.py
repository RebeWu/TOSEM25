
import json
import os
import json
import sys


class TrivyProcessor:
    def __init__(self, input_path, output_path):
        self.input_path = input_path
        self.output_path = output_path
        self.relation_triples = []
        self.processed_items = []
        self.processed_dicts = []
        self.all_components=set()

    def process_data(self):
        if not os.path.exists(self.input_path):
            output_file_path = f"{self.output_path}/trivy-out-0-compare.txt"
            with open(output_file_path, 'w') as output_file:
                output_file.write("")
            return
        with open(self.input_path, 'r') as json_file:
            data = json.load(json_file)
        if not data:
            output_file_path = f"{self.output_path}/trivy-out-0-compare.txt"
            with open(output_file_path, 'w') as output_file:
                output_file.write("")
            return
        data_components = data.get('components', [])
        for data_component in data_components:
            name = data_component.get("name", "null:null")
            bom_ref = data_component.get("bom-ref", "")
            if "pkg:npm" in bom_ref or "pkg:golang" in bom_ref or "pkg:pypi" in bom_ref or "cpe:2.3" in bom_ref or \
                "pkg:swid" in bom_ref or "pkg:nuget" in bom_ref :
                continue
            else:
                # if len(name.split(":"))!=2:
                if "pom.xml" in name or "go.mod" in name or "package-lock.json" in name or "requirements.txt" in name or "yarn.lock" in name\
                      or  "Gemfile.lock" in name  or "Pipfile.lock" in name or "Pipfile" in name or  "composer.lock" in name \
                        or "build.gradle" in name or "Cargo.toml" in name or "nuget.config" in name :
                    continue
                if len(name.split(":")) == 1:
                    print(bom_ref)
            version = data_component.get("version", "null")
            processed_item = f"{name}:{version}"
            self.all_components.add(processed_item)

        num = len(self.all_components)
        output_file_path = f"{self.output_path}/trivy-out-{num}-compare.txt"
        with open(output_file_path, 'w') as output_file:
            for processed_data in self.all_components:
                output_file.write("%s\n" % processed_data)
    def process_dependency(self):
        if not os.path.exists(self.input_path):
            with open(self.output_path + "/trivy-data.json", 'w', newline='', encoding='utf-8') as json_file:
                json.dump({}, json_file, indent=4, ensure_ascii=False)
            return 
        with open(self.input_path, 'r') as json_file:
            data = json.load(json_file)
        if not data:
            with open(self.output_path + "/trivy-data.json", 'w', newline='', encoding='utf-8') as json_file:
                json.dump({}, json_file, indent=4, ensure_ascii=False)
            return 

        mapping_dict = {}
        data_components = data.get('components', [])
        for data_component in data_components:
            dict_data = {}
            name = data_component.get("name", "null"),
            version = data_component.get("version", "null"),
            dict_data["bom-ref"] = data_component["bom-ref"]
            bom_ref = data_component.get("bom-ref", "")
            if "pkg:npm" in bom_ref or "pkg:golang" in bom_ref or "pkg:pypi" in bom_ref or "cpe:2.3" in bom_ref or \
                    "pkg:swid" in bom_ref or "pkg:nuget" in bom_ref or "pkg:github" in bom_ref:
                continue
            else:
                if "go.mod" in name or "package-lock.json" in name or "requirements.txt" in name or "yarn.lock" in name\
                      or "Gemfile.lock" in name  or "Pipfile.lock" in name or "Pipfile" in name or  "composer.lock" in name \
                        or "build.gradle" in name or "Cargo.toml" in name or "nuget.config" in name :
                    continue
            mapping_dict[data_component["bom-ref"]] = f"{name[0]}:{version[0]}"
        data_component1 = data.get('metadata', []).get("component", [])
        dict_data = {}
        dict_data["bom-ref"] = data_component1["bom-ref"]
        mapping_dict[data_component1["bom-ref"]] = f"project:version"
        data_dependencies = data.get('dependencies', [])
        relation_truples = []
        for data_dependency in data_dependencies:
            if len(data_dependency["dependsOn"]) != 0:
                for dependency in data_dependency["dependsOn"]:
                    if data_dependency["ref"] in mapping_dict and dependency in mapping_dict:
                        if mapping_dict[data_dependency["ref"]] == "project:version":
                            continue
                        else:
                            if "pom" in mapping_dict[data_dependency["ref"]]:
                                relation_truples.append(
                                    "project:version, " + mapping_dict[dependency].lower())
                            else:
                                relation_truples.append(mapping_dict[data_dependency["ref"]].lower()+", "+mapping_dict[dependency].lower())
        self.relation_triples=relation_truples
        self.save_to_tree()

    def save_to_tree(self):
        data_dict = {
            "dependencies": list(set(self.relation_triples))
        }
        with open(self.output_path+"/trivy-data.json", 'w', newline='', encoding='utf-8') as json_file:
            json.dump(data_dict, json_file, indent=4, ensure_ascii=False)





