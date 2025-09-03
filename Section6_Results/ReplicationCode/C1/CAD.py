#解析gt
import csv
import json
import os
def compare(new_gt, new_s):
    tp = 0
    fp = 0
    fn =0
    fn_set = set()
    fp_set = set()
    for tuple_gt in new_gt:
        found_f = False
        found_c = False
        list_gt_1 = tuple_gt[0]
        list_gt_2 = tuple_gt[1]
        for tuple_s in new_s:
                list_s_1 = tuple_s[0]
                list_s_2 = tuple_s[1]
                for item in list_gt_1:
                    for item2 in list_s_1:
                        if item in item2:
                            found_f = True
                            break
                    if found_f == True:
                        break
                for item in list_gt_2:
                    for item2 in list_s_2:
                        if item in item2:
                            found_c = True
                            break
                    if found_f == True:
                        break
                if found_f and found_c:
                    tp += 1
                    new_s.remove(tuple_s)
                    break
        if not found_f or not found_c:
            father = tuple_gt[0]
            child  = tuple_gt[1]
            if len(father) == 1:
                father_str =father[0]
            else:
                father_str = "or"
                for f in father:
                    father_str = father_str + "@" + f
            if len(child) == 1:
                child_str =child[0]
            else:
                child_str = "or"
                for c in child:
                    child_str = child_str + "@" + c
            fn_set.add(father_str+", "+child_str)
            fn = fn+1
    fp = len(new_s)
    for temp in new_s:
        father = temp[0]
        child = temp[1]
        if len(father) == 1:
            father_str = father[0]
        else:
            father_str = "or"
            for f in father:
                father_str = father_str + "@" + f
        if len(child) == 1:
            child_str = child[0]
        else:
            child_str = "or"
            for c in child:
                child_str = child_str + "@" + c
        fp_set.add(father_str + ", " + child_str)
    return tp,fn,fp,fn_set,fp_set


# groundtruth_path = "./241024R1/allgroundtruth_test77/groundtruth_dependency.json"
groundtruth_path = "/your_groundtruth_path/groundtruth_dependency.json"
with open(groundtruth_path,"r") as json_file:
    dict = json.load(json_file)
# root_path = "./241024R1/result77"
root_path = "/your_evaluation_data_path/C1_Evaluation_Data/C1_SBOM_Parser_Temp"
# base_list = os.listdir(root_path)
out ={}
out_path ="./out_1026"
# csv_file_path = 'dependency_all_10.csv'
csv_file_path = 'dependency_all_274.csv'
if not os.path.exists(out_path ):
    os.makedirs(out_path)
type_dict = {}

projects_name = os.listdir(root_path)

for name in projects_name:
    if name==".DS_Store":
        continue
    dict_project = {}
    tmp = root_path+"/"+name+"/tmp"
    print(tmp)
    gt_list = dict[name]

    if os.path.exists(out_path+"/"+name+".json"):
        with open(out_path+"/"+name+".json", "r") as json_file:
            out_specific = json.load(json_file)
        sbomtool_dict = out_specific["sbomtool"]
        # jbom_dict =out_specific["jbom"]
        syft_dict =out_specific["syft"]
        trivy_dict =out_specific["trivy"]
        spdx_dict = out_specific["spdx"]
        cdxgen_dict = out_specific["cdxgen"]
        # ossindex_dict = out_specific["ossindex"]
        owasp_dict = out_specific["owasp"]
        # github_dict = out_specific["github"]
    else :
        sbomtool_dict = {}
        jbom_dict = {}
        syft_dict = {}
        trivy_dict = {}
        spdx_dict = {}
        cdxgen_dict = {}
        ossindex_dict = {}
        owasp_dict = {}
        github_dict = {}
    out_specific = {}

    new_gt = []
    for line in gt_list:
        if "project:version, " in line:
            
            continue
        # print(line)
        line_gt= []
        father = line.split(",")[0].strip().lower()
        child = line.split(",")[1].strip().lower()
        if "or@" in father:
            fathers = father[3:].split("@")
            fathers_new =[]
            for item in fathers:
                str_new =""
                parts = item.split(":")
                for part in parts:
                    if part !="null":
                        str_new=str_new+part+"-"
                str_new = str_new.strip("-")
                fathers_new.append(str_new)
        else:
            fathers_new = []
            str_new = ""
            parts = father.split(":")
            for part in parts:
                if part != "null":
                    str_new = str_new + part + "-"
            str_new = str_new.strip("-")
            fathers_new.append(str_new)
        if "or@" in child:
            childs = child[3:].split("@")
            childs_new =[]
            for item in childs:
                str_new =""
                parts = item.split(":")
                for part in parts:
                    if part !="null":
                        str_new=str_new+part+"-"
                str_new = str_new.strip("-")
                childs_new.append(str_new)
        else:
            childs_new = []
            str_new = ""
            parts = child.split(":")
            for part in parts:
                if part != "null":
                    str_new = str_new + part + "-"
            str_new = str_new.strip("-")
            childs_new.append(str_new)
        new = (fathers_new, childs_new)
        new_gt.append(new)

    # sbom-tool
    sbomtool_path = tmp+"/sbom-data.json"
    print(sbomtool_path)
    if not os.path.exists(sbomtool_path):
        dependencies = []
        print("sbomtool not exist")
    else:
        with open(sbomtool_path, "r") as json_file:
            dict_s = json.load(json_file)
        dependencies = dict_s["dependencies"]
        print(len(dependencies))
    new_s = []
    for line in dependencies:
        if "project:version, " in line:
            
            continue
        line_s = []
        father = line.split(",")[0].strip().lower()
        child = line.split(",")[1].strip().lower()
        if "or@" in father:
            fathers = father[3:].split("@")
            fathers_new =[]
            for item in fathers:
                fathers_new.append(item.replace(":","-"))
        else:
            fathers_new = [father.replace(":","-")]
        if "or@" in child:
            childs = child[3:].split("@")
            childs_new =[]
            for item in childs:
                childs_new.append(item.replace(":","-"))
        else:
            childs_new = [child.replace(":","-")]
        new = (fathers_new, childs_new)
        new_s.append(new)
    tp,fn,fp,fn_set,fp_set = compare(new_gt,new_s)
    sbomtool_dict["P3"] = list(fn_set)
    sbomtool_dict["P4"] = list(fp_set)
    sbom_out ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["sbomtool"] =  sbom_out
    
    #syft
    syft_path = tmp+"/syft-data.json"
    if not os.path.exists(syft_path):
        dependencies = []
    else:
        with open(syft_path, "r") as json_file:
            dict_s = json.load(json_file)
        dependencies = dict_s["dependencies"]
    new_s = []
    for line in dependencies:
        if "project:version, " in line:
            
            continue
        line_s = []
        father = line.split(",")[0].strip().lower()
        child = line.split(",")[1].strip().lower()
        if "or@" in father:
            fathers = father[3:].split("@")
            fathers_new =[]
            for item in fathers:
                fathers_new.append(item.replace(":","-"))
        else:
            fathers_new = [father.replace(":","-")]
        if "or@" in child:
            childs = child[3:].split("@")
            childs_new =[]
            for item in childs:
                childs_new.append(item.replace(":","-"))
        else:
            childs_new = [child.replace(":","-")]
        new = (fathers_new, childs_new)
        new_s.append(new)
    tp,fn,fp,fn_set,fp_set = compare(new_gt,new_s)
    syft_dict["P3"] = list(fn_set)
    syft_dict["P4"] = list(fp_set)
    sbom_out ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["syft"] =  sbom_out
    
    #trivy
    trivy_path = tmp+"/trivy-data.json"
    if not os.path.exists(trivy_path):
        dependencies = []
    else:
        with open(trivy_path, "r") as json_file:
            dict_s = json.load(json_file)
        if dict_s:
            dependencies = dict_s["dependencies"]
        else:
            dependencies = []
    new_s = []
    for line in dependencies:
        if "project:version, " in line:
            
            continue
        line_s = []
        father = line.split(",")[0].strip().lower()
        child = line.split(",")[1].strip().lower()
        if "or@" in father:
            fathers = father[3:].split("@")
            fathers_new = []
            for item in fathers:
                fathers_new.append(item.replace(":", "-"))
        else:
            fathers_new = [father.replace(":", "-")]
        if "or@" in child:
            childs = child[3:].split("@")
            childs_new = []
            for item in childs:
                childs_new.append(item.replace(":", "-"))
        else:
            childs_new = [child.replace(":", "-")]
        new = (fathers_new, childs_new)
        new_s.append(new)
    tp, fn, fp, fn_set, fp_set = compare(new_gt, new_s)
    trivy_dict["P3"] = list(fn_set)
    trivy_dict["P4"] = list(fp_set)
    sbom_out = {
        "fp": fp,
        "fn": fn,
        "tp": tp
    }
    dict_project["trivy"] = sbom_out
    #spdxsbom
    spdxsbom_path = tmp+"/spdxsbom-data.json"
    if not os.path.exists(spdxsbom_path):
        dependencies = []
    else:
        with open(spdxsbom_path, "r") as json_file:
            dict_s = json.load(json_file)
        dependencies = dict_s["dependencies"]
    new_s = []
    for line in dependencies:
        if "project:version, " in line:
            
            continue
        line_s = []
        father = line.split(",")[0].strip().lower()
        child = line.split(",")[1].strip().lower()
        if "or@" in father:
            fathers = father[3:].split("@")
            fathers_new =[]
            for item in fathers:
                fathers_new.append(item.replace(":","-"))
        else:
            fathers_new = [father.replace(":","-")]
        if "or@" in child:
            childs = child[3:].split("@")
            childs_new =[]
            for item in childs:
                childs_new.append(item.replace(":","-"))
        else:
            childs_new = [child.replace(":","-")]
        new = (fathers_new, childs_new)
        new_s.append(new)
    tp,fn,fp,fn_set,fp_set = compare(new_gt,new_s)
    spdx_dict["P3"] = list(fn_set)
    spdx_dict["P4"] = list(fp_set)
    sbom_out ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["spdxsbom"] =  sbom_out
    #cdxgen
    cdxgen_path = tmp+"/cdxgen-data.json"
    if not os.path.exists(cdxgen_path):
        dependencies = []
    else:
        with open(cdxgen_path, "r") as json_file:
            dict_s = json.load(json_file)
        dependencies = dict_s["dependencies"]
    new_s = []
    for line in dependencies:
        if "project:version, " in line:
            
            continue
        line_s = []
        father = line.split(",")[0].strip().lower()
        child = line.split(",")[1].strip().lower()
        if "or@" in father:
            fathers = father[3:].split("@")
            fathers_new =[]
            for item in fathers:
                fathers_new.append(item.replace(":","-"))
        else:
            fathers_new = [father.replace(":","-")]
        if "or@" in child:
            childs = child[3:].split("@")
            childs_new =[]
            for item in childs:
                childs_new.append(item.replace(":","-"))
        else:
            childs_new = [child.replace(":","-")]
        new = (fathers_new, childs_new)
        new_s.append(new)
    tp,fn,fp,fn_set,fp_set = compare(new_gt,new_s)
    cdxgen_dict["P3"] = list(fn_set)
    cdxgen_dict["P4"] = list(fp_set)
    sbom_out ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["cdxgen"] =  sbom_out
    

    #owasp
    owasp_path = tmp+"/owasop-data.json"
    if not os.path.exists(owasp_path):
        print("owasp not exist")
        dependencies = []
    else:
        with open(owasp_path, "r") as json_file:
            dict_s = json.load(json_file)
        dependencies = dict_s["dependencies"]
        print(len(dependencies))
    new_s = []
    for line in dependencies:
        if "project:version, " in line:
            continue
        line_s = []
        father = line.split(",")[0].strip().lower()
        child = line.split(",")[1].strip().lower()
        if "or@" in father:
            fathers = father[3:].split("@")
            fathers_new =[]
            for item in fathers:
                fathers_new.append(item.replace(":","-"))
        else:
            fathers_new = [father.replace(":","-")]
        if "or@" in child:
            childs = child[3:].split("@")
            childs_new =[]
            for item in childs:
                childs_new.append(item.replace(":","-"))
        else:
            childs_new = [child.replace(":","-")]
        new = (fathers_new, childs_new)
        new_s.append(new)
    tp,fn,fp,fn_set,fp_set = compare(new_gt,new_s)
    owasp_dict["P3"] = list(fn_set)
    owasp_dict["P4"] = list(fp_set)
    sbom_out ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["owasp"] =  sbom_out
    out[name] = dict_project

    out_specific["sbomtool"]= sbomtool_dict
    # out_specific["github"]= github_dict
    # out_specific["jbom"]= jbom_dict
    out_specific["syft"]= syft_dict
    out_specific["trivy"]= trivy_dict
    out_specific["spdx"]= spdx_dict
    out_specific["cdxgen"]= cdxgen_dict
    # out_specific["ossindex"]= ossindex_dict
    out_specific["owasp"]= owasp_dict

    with open(out_path+"/"+name+".json", "w") as json_file:
        json.dump(out_specific, json_file, indent=4, ensure_ascii=False)



# Writing to CSV file
with open(csv_file_path, 'w', newline='') as csvfile:
    # Creating a CSV writer object
    csv_writer = csv.writer(csvfile)

    header = ['Project', 
              'sbomtool_FP', 'sbomtool_FN', 'sbomtool_TP',"sbomtool_pre","sbomtool_recall","sbomtool_pf1",
              'syft_FP', 'syft_FN', 'syft_TP', "syft_pre","syft_recall","syft_pf1",
              'trivy_FP', 'trivy_FN', 'trivy_TP',"trivy_pre","trivy_recall","trivy_pf1", 
              'spdxsbom_FP', 'spdxsbom_FN', 'spdxsbom_TP', "spdxsbom_pre","spdxsbom_recall","spdxsbom_pf1",
              'cdxgen_FP', 'cdxgen_FN', 'cdxgen_TP',"cdxgen_pre","cdxgen_recall","cdxgen_pf1",
              'owasp_FP', 'owasp_FN', 'owasp_TP',"owasp_pre","owasp_recall","owasp_pf1"]
    csv_writer.writerow(header)

    # Writing data
    for project, tools in out.items():
        row = [project]
        for tool, metrics in tools.items():
            if metrics['tp'] == 0:
                pre =0
                recall = 0
                f1 = 0
            else:
                pre = metrics['tp']/(metrics['tp']+metrics['fp'])
                recall = metrics['tp']/(metrics['tp']+metrics['fn'])
                f1 = 2 * recall * pre / (recall + pre)
            row_add = [metrics['fp'], metrics['fn'], metrics['tp'],pre,recall,f1]
            row.extend(row_add)
        # row.extend(type_dict[project])
        csv_writer.writerow(row)

print(f"CSV file saved at: {csv_file_path}")