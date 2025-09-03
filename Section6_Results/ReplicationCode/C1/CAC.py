import csv
import json
import os.path
import re
import sys
def compare_txt_owasp( groundtruths, component_set):
    tp = 0
    fn = 0
    fp = 0
    fn_set = set()
    fp_set = set()
    for groundtruth in groundtruths:
        if "or@" in groundtruth:
            gavs = groundtruth.lstrip("or@").split("@")
            flag = 0
            for item in component_set:
                if "or@" in item:
                    for gav in gavs:
                        if gav.lower() in item:
                            flag =1
                            tp = tp + 1
                            break
                    if flag==1:
                        break
                else:
                    if item in groundtruth.lstrip("or@").lower():
                        flag = 1
                        tp = tp + 1
                        break
            if flag ==0:
                fn_set.add(groundtruth)
                fn = fn + 1
            else:
                component_set.remove(item)
        else:
            groupid = groundtruth.split(":")[0]
            artifactid = groundtruth.split(":")[1]
            version = groundtruth.split(":")[2]
            if groupid == "null":
                # 私有jar
                if version == "null":
                    flag = 0
                    line_remove = ""
                    name = artifactid
                    for line in component_set:
                        gav_c = line.replace(":", "-")
                        if name in gav_c:
                            flag = 1
                            line_remove = line
                            break
                    if flag == 1:
                        component_set.remove(line_remove)
                        tp = tp + 1
                    else:
                        fn_set.add(groundtruth)
                        fn = fn + 1
                else:
                    flag = 0
                    line_remove = ""
                    name = artifactid + "-" + version
                    for line in component_set:
                        gav_c = line.replace(":", "-")
                        if name in gav_c:
                            flag = 1
                            line_remove = line
                            break
                    if flag == 1:
                        component_set.remove(line_remove)
                        tp = tp + 1
                    else:
                        fn_set.add(groundtruth)
                        fn = fn + 1
            else:
                flag = 0
                for line in component_set:
                    if groundtruth.lower() in line:
                        component_set.remove(line)
                        tp = tp + 1
                        flag =1
                        break
                if flag ==0:
                    fn_set.add(groundtruth)
                    fn = fn + 1
    fp_set = component_set
    fp = len(component_set)
    return tp, fn, fp,fn_set,fp_set

def compare_txt( groundtruths, component_set):
    tp = 0
    fn = 0
    fp = 0
    fn_set = set()
    fp_set = set()
    for groundtruth in groundtruths:
        if "or@" in groundtruth:
            gavs = groundtruth.lstrip("or@").split("@")
            flag = 0
            for gav in gavs:
                # groupid = gav.split(":")[0]
                # artifactid = gav.split(":")[1]
                # version = gav.split(":")[2]
                #
                if gav.lower() in component_set:
                    component_set.remove(gav.lower())
                    if flag == 0:
                        tp = tp + 1
                        flag = 1
            if flag == 0:
                fn_set.add(groundtruth)
                fn = fn + 1
        else:
            groupid = groundtruth.split(":")[0]
            artifactid = groundtruth.split(":")[1]
            version = groundtruth.split(":")[2]
            if groupid == "null":
                # 私有jar
                if version == "null":
                    flag = 0
                    line_remove = ""
                    name = artifactid
                    for line in component_set:
                        gav_c = line.replace(":", "-")
                        if name in gav_c:
                            flag = 1
                            line_remove = line
                            break
                    if flag == 1:
                        component_set.remove(line_remove)
                        tp = tp + 1
                    else:
                        fn_set.add(groundtruth)
                        fn = fn + 1
                else:
                    flag = 0
                    line_remove = ""
                    name = artifactid + "-" + version
                    for line in component_set:
                        gav_c = line.replace(":", "-")
                        if name in gav_c:
                            flag = 1
                            line_remove = line
                            break
                    if flag == 1:
                        component_set.remove(line_remove)
                        tp = tp + 1
                    else:
                        fn_set.add(groundtruth)
                        fn = fn + 1
            else:
                if groundtruth.lower() in component_set:
                    component_set.remove(groundtruth.lower())
                    tp = tp + 1
                else:
                    fn_set.add(groundtruth)
                    fn = fn + 1
    fp_set = component_set
    fp = len(component_set)
    return tp, fn, fp,fn_set,fp_set

# fp:误报
# fn:漏报
# tp:right
#初始化
out = {
}
pom_package_pattern = r"pom-out-(\d+)-compare.txt"
jbom_package_pattern = r"jbom-out-(\d+)-compare.txt"
sbomtool_package_pattern = r"sbomtool-out-(\d+)-compare.txt"
syft_package_pattern = r"syft-out-(\d+)-compare.txt"
trivy_package_pattern = r"trivy-out-(\d+)-compare.txt"
spdxsbom_package_pattern = r"spdxsbom-out-(\d+)-compare.txt"
cdxgen_package_pattern = r"cdxgen-out-(\d+)-compare.txt"
maventree_package_pattern = r"maventree-out-(\d+)-compare.txt"
ossindex_package_pattern = r"ossindex-out-(\d+)-compare.txt"
owasp_package_pattern = r"owasp-out-(\d+)-compare.txt"
github_package_pattern = r"github-tool-out-(\d+)-compare.txt"
#rq1
out_path ="./out_1026"
if not os.path.exists(out_path ):
    os.makedirs(out_path)
GroundTruth_path = "/your_path/C1_Groundtruth/all.json"
with open(GroundTruth_path, "r") as json_file:
# with open("./241024R1/allgroundtruth_test/all.json","r") as json_file:
    groundtruth  = json.load(json_file)
csv_file_path = 'C1_Component.csv'
# root_path = "./241024R1/sbom_result1"
root_path = "/your_path/C1_SBOM_Parser_Temp"
base_list = os.listdir(root_path)
type_dict = {}
for base in base_list:
    root_tmp = os.path.join(root_path,base)
    projects_name = os.listdir(root_tmp)
    type_now = "-1"
    for name in projects_name:
        type_dict[name] = type_now

for key,value in groundtruth.items():
    if os.path.exists(out_path+"/"+key+".json"):
        with open(out_path+"/"+key+".json", "r") as json_file:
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
        syft_dict = {}
        trivy_dict = {}
        spdx_dict = {}
        cdxgen_dict = {}
        owasp_dict = {}
        github_dict = {}
    out_specific = {}
    print(key)
    value_new = set()
    for item in value:
        value_new.add(item.lower())
    value = value_new
    dict_project ={}
    project_name = key
    root = root_path

    project_path = os.path.join(root,project_name)
    tmp_path = os.path.join(project_path,"tmp")
    file_lists = os.listdir(tmp_path)
    #sbom tool
    sbomtool_filename = [file_name for file_name in file_lists if re.match(sbomtool_package_pattern, file_name)]
    if len(sbomtool_filename) != 1:
        #有多个比较文件
        print("can't find " + sbomtool_package_pattern)
        sys.exit()
    sbomtool_path = os.path.join(tmp_path,sbomtool_filename[0])
    with open(sbomtool_path,"r") as file:
        lines = file.readlines()
    component_set = set()
    for line in lines:
        component_set.add(line.strip("\n").lower())
    tp, fn, fp,fn_set,fp_set = compare_txt(value,component_set)
    sbomtool_dict["P1"] = list(fn_set)
    sbomtool_dict["P2"] = list(fp_set)
    dict ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["sbomtool"] =  dict
    out[project_name] = dict_project
   
    #syft
    syft_filename = [file_name for file_name in file_lists if re.match(syft_package_pattern, file_name)]
    if len(syft_filename) != 1:
        #有多个比较文件
        print("can't find " + syft_package_pattern)
        sys.exit()
    syft_path = os.path.join(tmp_path,syft_filename[0])
    with open(syft_path,"r") as file:
        lines = file.readlines()
    component_set = set()
    for line in lines:
        component_set.add(line.strip("\n").lower())
    tp, fn, fp,fn_set,fp_set = compare_txt(value,component_set)
    syft_dict["P1"] = list(fn_set)
    syft_dict["P2"] = list(fp_set)
    dict ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["syft"] =  dict
    out[project_name] = dict_project
    #trivy
    trivy_filename = [file_name for file_name in file_lists if re.match(trivy_package_pattern, file_name)]
    if len(trivy_filename) != 1:
        #有多个比较文件
        print("can't find " + trivy_package_pattern)
        sys.exit()
    trivy_path = os.path.join(tmp_path,trivy_filename[0])
    with open(trivy_path,"r") as file:
        lines = file.readlines()
    component_set = set()
    for line in lines:
        component_set.add(line.strip("\n").lower())
    tp, fn, fp,fn_set,fp_set = compare_txt(value,component_set)
    trivy_dict["P1"] = list(fn_set)
    trivy_dict["P2"] = list(fp_set)
    dict ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["trivy"] =  dict
    out[project_name] = dict_project

    #spdx
    spdxsbom_filename = [file_name for file_name in file_lists if re.match(spdxsbom_package_pattern, file_name)]
    if len(spdxsbom_filename) != 1:
        #有多个比较文件
        print("can't find " + spdxsbom_package_pattern)
        sys.exit()
    spdxsbom_path = os.path.join(tmp_path,spdxsbom_filename[0])
    with open(spdxsbom_path,"r") as file:
        lines = file.readlines()
    component_set = set()
    for line in lines:
        component_set.add(line.strip("\n").lower())
    tp, fn, fp,fn_set,fp_set = compare_txt(value,component_set)
    spdx_dict["P1"] = list(fn_set)
    spdx_dict["P2"] = list(fp_set)
    dict ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["spdxsbom"] =  dict
    out[project_name] = dict_project

    #cdxgen
    cdxgen_filename = [file_name for file_name in file_lists if re.match(cdxgen_package_pattern, file_name)]
    if len(cdxgen_filename) != 1:
        #有多个比较文件
        print("can't find " + cdxgen_package_pattern)
        sys.exit()
    cdxgen_path = os.path.join(tmp_path,cdxgen_filename[0])
    with open(cdxgen_path,"r") as file:
        lines = file.readlines()
    component_set = set()
    for line in lines:
        component_set.add(line.strip("\n").lower())
    tp, fn, fp,fn_set,fp_set = compare_txt(value,component_set)
    cdxgen_dict["P1"] = list(fn_set)
    cdxgen_dict["P2"] = list(fp_set)
    dict ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["cdxgen"] =  dict
    out[project_name] = dict_project

    #owasp
    owasp_filename = [file_name for file_name in file_lists if re.match(owasp_package_pattern, file_name)]
    if len(owasp_filename) != 1:
        #有多个比较文件
        print("can't find " + owasp_package_pattern)
        sys.exit()
    owasp_path = os.path.join(tmp_path,owasp_filename[0])
    with open(owasp_path,"r") as file:
        lines = file.readlines()
    component_set = set()
    for line in lines:
        component_set.add(line.strip("\n").lower())
    tp, fn, fp,fn_set,fp_set = compare_txt_owasp(value,component_set)
    owasp_dict["P1"] = list(fn_set)
    owasp_dict["P2"] = list(fp_set)
    dict ={
        "fp": fp,
        "fn":fn,
        "tp": tp
    }
    dict_project["owasp"] =  dict
    # out[project_name] = dict_project
    out[project_name] = dict_project
    out_specific["sbomtool"]= sbomtool_dict
    # out_specific["github"]= github_dict
    # out_specific["jbom"]= jbom_dict
    out_specific["syft"]= syft_dict
    out_specific["trivy"]= trivy_dict
    out_specific["spdx"]= spdx_dict
    out_specific["cdxgen"]= cdxgen_dict
    # out_specific["ossindex"]= ossindex_dict
    out_specific["owasp"]= owasp_dict

    with open(out_path+"/"+key+".json", "w") as json_file:
        json.dump(out_specific, json_file, indent=4, ensure_ascii=False)

print(out)


# Writing to CSV file
with open(csv_file_path, 'w', newline='') as csvfile:
    # Creating a CSV writer object
    csv_writer = csv.writer(csvfile)

    header = ['Project', 'sbomtool_FP', 'sbomtool_FN', 'sbomtool_TP',"sbomtool_pre","sbomtool_recall","sbomtool_f1"
            , 'syft_FP', 'syft_FN', 'syft_TP', "syft_pre","syft_recall","syft_f1",
              'trivy_FP', 'trivy_FN', 'trivy_TP',"trivy_pre","trivy_recall","trivy_f1"
            , 'spdxsbom_FP', 'spdxsbom_FN', 'spdxsbom_TP', "spdxsbom_pre","spdxsbom_recall","spdxsbom_f1",
              'cdxgen_FP', 'cdxgen_FN', 'cdxgen_TP',"cdxgen_pre","cdxgen_recall","cdxgen_f1",
              'owasp_FP', 'owasp_FN', 'owasp_TP',"owasp_pre","owasp_recall","owasp_f1",]        
    
    csv_writer.writerow(header)

    # Writing data
    for project, tools in out.items():
        row = [project]
        for tool, metrics in tools.items():
            # print(tool)
            if metrics['tp']+metrics['fp'] == 0:
                pre = 0
            else:
                pre = metrics['tp']/(metrics['tp']+metrics['fp'])
            if metrics['tp']+metrics['fn'] == 0:
                recall = 0
            else:
                recall = metrics['tp']/(metrics['tp']+metrics['fn'])
                print(recall)
            if recall+pre == 0:
                f1 = 0
            else:
                f1 = 2*recall*pre/(recall+pre)
            row_add = [metrics['fp'], metrics['fn'], metrics['tp'],pre,recall,f1]
            row.extend(row_add)
        # row.extend(type_dict[project])
        csv_writer.writerow(row)

print(f"CSV file saved at: {csv_file_path}")

    #sbomtool