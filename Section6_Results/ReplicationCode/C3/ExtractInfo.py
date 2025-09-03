import json
import re
import shutil
import sys
import os
import sys
# sys.path.append("/home/xxx/file/SBOM-save-main/")

import pandas as pd
from end_out.scripts.OWASPProcess import OWASPProcess
from end_out.scripts.maventreeProcess import maventreeProcess
from end_out.scripts.syftProcess import syftProcessor
from end_out.scripts.TrivyProcessor import TrivyProcessor
from end_out.scripts.sbomtoolProcessor import sbomtoolProcessor
from end_out.scripts.maventreeRepair import maventreeRepair
from end_out.scripts.spdxsbomProcessor import spdxsbomProcessor
from end_out.scripts.cdxgenProcessor import cdxgenProcessor
# 首先，要分析所有sbom工具和sca工具的component dependency

sboms_paths = [ "/your_path/C3_Evaluation_Data/C3_SBOM"]
out_roots = "/your_path/ReplicationCode/C3/text"

#   sbom-tool
for sboms_path in sboms_paths:
    out_root = out_roots
    # 
    # +"/"+sboms_path.split("/")[-1]
    if not os.path.exists(out_root):
        os.mkdir(out_root)
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        sbomtool_path_root = os.path.join(sboms_path,project)
        sbomtool_path = sbomtool_path_root+"//_manifest/spdx_2.2/manifest.spdx.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        sbomTool = sbomtoolProcessor(sbomtool_path,output_path)
        sbomTool.process_sbomtool_files()
        sbomTool.save_to_file()
# # #jbom
# for sboms_path in sboms_paths:
#     out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
#     project_names = os.listdir(sboms_path)
#     for project in project_names:
#         if project.endswith(".txt"):
#             continue
#         jbom_path_p = os.path.join(sboms_path,project)
#         jbom_path = jbom_path_p+"/jbom"
#         out_root_p = os.path.join(out_root,project)
#         if not os.path.exists(out_root_p):
#             os.makedirs(out_root_p)
#         output_path = os.path.join(out_root_p,"tmp")
#         if not os.path.exists(output_path):
#             os.makedirs(output_path)
#         jbom = jbomProcess(jbom_path,output_path)
#         jbom.process_jbom_files()
#         jbom.save_to_file()
#syft
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]

    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        syft_path_p = os.path.join(sboms_path,project)
        syft_path = syft_path_p+"/syft.spdx.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        syft = syftProcessor(syft_path,output_path)
        syft.process_syft_file()
        syft.save_to_file()
#
# #trivy
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        trivy_path_p = os.path.join(sboms_path,project)
        trivy_path = trivy_path_p+"/trivy.result.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        trivy = TrivyProcessor(trivy_path,output_path)
        trivy.process_data()
        # trivy.extractTrivyComponentAndDependency()
        # trivy.save_to_tree()
# #spdxsbom
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        spdxsbom_path_p = os.path.join(sboms_path,project)
        spdxsbom_path = spdxsbom_path_p+"/bom-Java-Maven.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        spdxsbom = spdxsbomProcessor(spdxsbom_path,output_path)
        spdxsbom.process_spdxsbom_files()
        spdxsbom.save_to_file()

# #cdxgen
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        print(project)
        if project.endswith(".txt"):
            continue
        cdxgen_path_p = os.path.join(sboms_path,project)
        cdxgen_path = cdxgen_path_p+"/bom.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        cdxgen = cdxgenProcessor(cdxgen_path,output_path)
        cdxgen.process_data()
        # cdxgen.extractcdxgenComponentAndDependency()
        # cdxgen.save_to_tree()
# maven
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        maventree_path_p = os.path.join(sboms_path, project)
        maventree_path = maventree_path_p+"/maven_tree.log"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        output_repair_path = output_path + "/maventree_repair.log"
        repair_maventree = maventreeRepair(maventree_path, output_repair_path)  # 获得修复后的maventree信息
        repair_maventree.repair_text()
        maventree = maventreeProcess(output_repair_path,output_path)
        maventree.process_maventree_txt()
        maventree.save_to_file()
# owasp
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        print(project)
        owasp_path_p = os.path.join(sboms_path, project)
        owasp_path = owasp_path_p+"/dependency-check-report.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        owasp = OWASPProcess(owasp_path,output_path)
        owasp.component_process()
        owasp.save_to_file()
        # owasp.save_to_tree()
# #ossindex
# for sboms_path in sboms_paths:
#     out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
#     project_names = os.listdir(sboms_path)
#     for project in project_names:
#         if project.endswith(".txt"):
#             continue
#         print(project)
#         ossindex_path_p = os.path.join(sboms_path, project)
#         ossindex_path = ossindex_path_p+"/ossindex.json"
#         out_root_p = os.path.join(out_root,project)
#         if not os.path.exists(out_root_p):
#             os.makedirs(out_root_p)
#         output_path = os.path.join(out_root_p,"tmp")
#         if not os.path.exists(output_path):
#             os.makedirs(output_path)
#         ossindex = ossindexProcess(ossindex_path,output_path)
#         ossindex.process_data()

# dependency
# maven
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        output_repair_path = output_path + "/maventree_repair.log"
        maventree = maventreeProcess(output_repair_path,output_path)
        maventree.process_maventree_txt()
        maventree.save_to_tree()
# for sboms_path in sboms_paths:
    
#     out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
#     if not os.path.exists(out_root):
#         os.mkdir(out_root)
#     project_names = os.listdir(sboms_path)
#     for project in project_names:
#         if project == "apache__atlas":continue
#         if project == "201206030__novel-plus":continue
#         if project.endswith(".txt"):
#             continue
#         sbomtool_path_root = os.path.join(sboms_path,project)
#         sbomtool_path = sbomtool_path_root+"//github.json"
#         out_root_p = os.path.join(out_root,project)
#         if not os.path.exists(out_root_p):
#             os.makedirs(out_root_p)
#         output_path = os.path.join(out_root_p,"tmp")
#         if not os.path.exists(output_path):
#             os.makedirs(output_path)
#         githubtool = githubProcessor(sbomtool_path,output_path)
#         githubtool.process_dependency()
#         githubtool.save_dependencies()
# sbom-tool
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        sbomtool_path_root = os.path.join(sboms_path,project)
        sbomtool_path = sbomtool_path_root+"/_manifest/spdx_2.2/manifest.spdx.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        sbomTool = sbomtoolProcessor(sbomtool_path,output_path)
        sbomTool.process_dependency()
# # jbom
# for sboms_path in sboms_paths:
#     out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
#     project_names = os.listdir(sboms_path)
#     for project in project_names:
#         if project.endswith(".txt"):
#             continue
#         jbom_path_p = os.path.join(sboms_path,project)
#         jbom_path = jbom_path_p+"/jbom"
#         out_root_p = os.path.join(out_root,project)
#         if not os.path.exists(out_root_p):
#             os.makedirs(out_root_p)
#         output_path = os.path.join(out_root_p,"tmp")
#         if not os.path.exists(output_path):
#             os.makedirs(output_path)
#         jbom = jbomProcess(jbom_path,output_path)
#         jbom.process_dependency()

for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        print(project)
        syft_path_p = os.path.join(sboms_path,project)
        syft_path = syft_path_p+"/syft.spdx.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        syft = syftProcessor(syft_path,output_path)
        syft.process_dependency()

#trivy
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        print(project)
        trivy_path_p = os.path.join(sboms_path,project)
        trivy_path = trivy_path_p+"/trivy.result.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        trivy = TrivyProcessor(trivy_path,output_path)
        trivy.process_dependency()
# spdxsbom
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        spdxsbom_path_p = os.path.join(sboms_path,project)
        spdxsbom_path = spdxsbom_path_p+"/bom-Java-Maven.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        spdxsbom = spdxsbomProcessor(spdxsbom_path,output_path)
        spdxsbom.process_dependency()
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        cdxgen_path_p = os.path.join(sboms_path,project)
        cdxgen_path = cdxgen_path_p+"/bom.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        cdxgen = cdxgenProcessor(cdxgen_path,output_path)
        cdxgen.process_dependency()
for sboms_path in sboms_paths:
    out_root = out_roots
    # +"/"+sboms_path.split("/")[-1]
    project_names = os.listdir(sboms_path)
    for project in project_names:
        if project == ".DS_Store":continue
        if project.endswith(".txt"):
            continue
        print(project)
        owasp_path_p = os.path.join(sboms_path, project)
        owasp_path = owasp_path_p+"/dependency-check-report.json"
        out_root_p = os.path.join(out_root,project)
        if not os.path.exists(out_root_p):
            os.makedirs(out_root_p)
        output_path = os.path.join(out_root_p,"tmp")
        if not os.path.exists(output_path):
            os.makedirs(output_path)
        owasp = OWASPProcess(owasp_path,output_path)
        owasp.component_dependency()