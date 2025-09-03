import os
import shutil
import subprocess
import sys
import time
import numpy as np
import logging
import sys

logging.basicConfig(filename='run.log',
                    filemode='a',
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    datefmt='%m/%d/%Y %H:%M:%S',
                    level=logging.DEBUG)
logger = logging.getLogger(__name__)

class AutoGetSboms:
    def __init__(self,project_path,tools_path,save_path,save_paths):
        self.project_path = project_path
        self.tools_path = tools_path
        self.save_path = save_path
        self.save_paths = save_paths
        self.timelist={}
        self.ensure_directory(save_path)

    def ensure_directory(self, path):
        """Ensure that the directory exists. If not, it creates it."""
        if not os.path.exists(path):
            try:
                os.makedirs(path)
                logger.info(f"Directory created: {path}")
            except OSError as e:
                logger.error(f"Failed to create directory {path}: {e}")
                raise Exception(f"Failed to create directory {path}: {e}")
    def sca_auto(self):

        name = self.project_path.split("/")[-1]
        command_owasp = self.tools_path+"/dependency-check/bin/dependency-check.sh  --format JSON --project \""+name+"\" " \
                        "--noupdate --prettyPrint  --scan \""+self.project_path+"\" --out "+self.save_path
        # command_ossindex = "mvn org.sonatype.ossindex.maven:ossindex-maven-plugin:audit  -Dossindex.fail=false -Dossindex.reportFile="+self.save_path+"/ossindex.json"
        try:
            start_time = time.time()  # 记录开始时间
            subprocess.run(command_owasp, shell=True, check=True, cwd=self.project_path)
            end_time = time.time()  # 记录结束时间
            execution_time = end_time - start_time  # 计算执行时间
            logger.info("owasp execute successfully: {subdir_path}")
            logger.info("owasp executed successfully in {:.2f} seconds!".format(execution_time))
            self.timelist["owasp"]=execution_time
            with open(self.save_paths + "/successsowasp.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path + '\n')
        except subprocess.TimeoutExpired:
            logger.error("owasp command timed out after {} seconds.".format(timeout_seconds))
            with open(self.save_paths + "/failedowasptimeout.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')
        except subprocess.CalledProcessError as e:
            logger.info("owasp execute failed. Error: {subdir_path}", e)
            with open(self.save_paths + "/failedowasperror.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')
    def get_sbom_tool(self):
        tool_path = os.path.join(self.tools_path, "sbom-tool")
        sbomtool_command = tool_path + " generate -b " + self.save_path + " -bc " + self.project_path + " -pn example -pv version1 -ps sbom-tool"
        try:
            start_time2 = time.time()  # 记录开始时间
            subprocess.run(sbomtool_command, shell=True, check=True)
            end_time2 = time.time()  # 记录结束时间
            execution_time2 = end_time2 - start_time2  # 计算执行时间
            logger.info("Sbom-tool executed successfully in {:.2f} seconds!".format(execution_time2))
            self.timelist["Sbom-tool"]=execution_time2
            with open(self.save_paths + "/successsbomtool.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path +'\n')
        except subprocess.TimeoutExpired:
            logger.error("Sbom-tool command timed out after {} seconds.".format(timeout_seconds))
            with open(self.save_paths + "/failedsbomtooltimeout.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')
        except subprocess.CalledProcessError as e:
            logger.info("Sbom-toolexecute failed. Error: {subdir_path}", e)
            with open(self.save_paths + "/failedsbomtoolerror.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')
    def get_maven_tree(self):
        mvn_command = "mvn dependency:tree -Dverbose=true --fail-never > "+self.save_path+"/maven_tree.log"
        try:
            start_time8 = time.time()  # 记录开始时间
            subprocess.run(mvn_command, shell=True, cwd=self.project_path)
            end_time8 = time.time()  # 记录结束时间
            execution_time8 = end_time8 - start_time8  # 计算执行时间
            logger.info("Maven tree executed successfully in {:.2f} seconds!".format(execution_time8))
            logger.info("Maven tree execute successfully: {subdir_path}")
            self.timelist["Maven tree"]=execution_time8
            with open(self.save_paths+"/successsmaven.txt",'a+', encoding='utf8') as f:
                f.write(self.project_path + '\n')
        except subprocess.TimeoutExpired:
            logger.error("Maven tree command timed out after {} seconds.".format(timeout_seconds))
            with open(self.save_paths + "/failedmaventimueout.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')
        except subprocess.CalledProcessError as e:
            logger.info("Maven tree execute failed. Error: {subdir_path}", e)
            with open(self.save_paths+"/failedmavenerror.txt",'a+', encoding='utf8') as f:
                f.write(self.project_path + '\n')
    def get_syft(self):
        tool_path = os.path.join(self.tools_path,"syft")
        syft_command = tool_path+"/syft "+self.project_path+" -o spdx-json > "+self.save_path+"/syft.spdx.json"
        try:
            start_time4 = time.time()  # 记录开始时间
            subprocess.run(syft_command, shell=True, check=True)
            end_time4 = time.time()  # 记录结束时间
            execution_time4 = end_time4 - start_time4 # 计算执行时间
            logger.info("syft executed successfully in {:.2f} seconds!".format(execution_time4))
            logger.info("syft execute successfully: {subdir_path}")
            self.timelist["syft"]=execution_time4
            with open(self.save_paths + "/successssyft.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')
        except subprocess.TimeoutExpired:
            logger.error("syft command timed out after {} seconds.".format(timeout_seconds))
            with open(self.save_paths + "/failedsyfttimeout.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path + '\n')
        except subprocess.CalledProcessError as e:
            logger.info("syft execute failed. Error: {subdir_path}", e)
            with open(self.save_paths + "/failedsyfterror.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')

    def get_trivy(self):
        tool_path = os.path.join(self.tools_path,"trivy")
        trivy_command = tool_path+" fs --format cyclonedx --output "+self.save_path+"/trivy.result.json "+self.project_path
        try:
            start_time5 = time.time()  # 记录开始时间
            subprocess.run(trivy_command, shell=True, check=True)
            end_time5 = time.time()  # 记录结束时间
            execution_time5 = end_time5 - start_time5  # 计算执行时间
            logger.info("trivy executed successfully in {:.2f} seconds!".format(execution_time5))
            logger.info("trivy execute successfully: {subdir_path}")
            self.timelist["trivy"]=execution_time5
            with open(self.save_paths + "/successstrivy.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')
        except subprocess.TimeoutExpired:
            logger.error("trivy command timed out after {} seconds.".format(timeout_seconds))
            with open(self.save_paths + "/failedtrivytimeout.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path + '\n')
        except subprocess.CalledProcessError as e:
            logger.info("trivyexecute failed. Error: {subdir_path}", e)
            with open(self.save_paths + "/failedtrivyerror.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')

    def get_spdxsbom(self):
        tool_path = os.path.join(self.tools_path,"spdx-sbom-generator")
        if not os.path.exists(tool_path):
            shutil.copy(tool_path, self.project_path)
        spdxsbom_command = tool_path+" --format JSON -o "+ self.save_path
        try:
            start_time7 = time.time()  # 记录开始时间
            # with open(self.save_path + "/log.txt", "a+") as f:
            #     subprocess.run(spdxsbom_command, shell=True, check=True, stdout=f,cwd=self.project_path,text=True)
            subprocess.run(spdxsbom_command, shell=True, check=True, cwd=self.project_path)
            end_time7 = time.time()  # 记录结束时间
            execution_time7 = end_time7 - start_time7 # 计算执行时间
            logger.info("spdx-sbom executed successfully in {:.2f} seconds!".format(execution_time7))
            logger.info("spdx-sbom execute successfully: {subdir_path}")
            self.timelist["spdx-sbom"]=execution_time7
            with open(self.save_paths + "/successsspdx.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path + '\n')
        except subprocess.TimeoutExpired:
            logger.error("spdx-sbom command timed out after {} seconds.".format(timeout_seconds))
            with open(self.save_paths + "/failedspdxtimeout.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')
        except subprocess.CalledProcessError as e:
            logger.info("spdx-sbom execute failed. Error: {subdir_path}", e)
            with open(self.save_paths + "/failedspdxerror.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')

    def get_cdxgen(self):
        tool_path = os.path.join(self.tools_path,"cdxgen")
        if not os.path.exists(tool_path):
            shutil.copy(tool_path, self.project_path)
        cdxgen_command = tool_path+" -t java -o  "+ self.save_path + "/bom.json --required-only"
        try:
            start_time6 = time.time()  # 记录开始时间
            subprocess.run(cdxgen_command, shell=True, check=True, cwd=self.project_path)
            end_time6 = time.time()  # 记录结束时间
            execution_time6 = end_time6 - start_time6  # 计算执行时间
            logger.info("cdxgen executed successfully in {:.2f} seconds!".format(execution_time6))
            self.timelist["cdxgen"] = execution_time6
            logger.info("cdxgen executed successfully: {}".format(self.project_path))
            with open(self.save_paths + "/successscdxgen.txt", 'a+', encoding='utf8') as f:
            	f.write(self.project_path + '\n')
        except subprocess.TimeoutExpired:
            logger.error("cdxgen command timed out after {} seconds.".format(timeout_seconds))
            with open(self.save_paths + "/failedcdxgentimeout.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')
        except subprocess.CalledProcessError as e:
            logger.error("cdxgen execution failed. Error: {}".format(e))
            with open(self.save_paths + "/failedcdxgenerror.txt", 'a+', encoding='utf8') as f:
                f.write(self.project_path  + '\n')


def create_directory(path):
    # 检查路径是否存在
    if not os.path.exists(path):
        try:
            # 创建路径
            os.makedirs(path)
            logger.info("路径 '{path}' 创建成功！")
            return True
        except OSError as e:
            logger.info("创建路径 '{path}' 失败：{e}")
            return False
    else:
        logger.info("路径 '{path}' 已经存在。")
        return False
        

if __name__ == "__main__":
    # 检查是否提供了足够的命令行参数
    if len(sys.argv) != 4:  # 因为sys.argv的长度至少为1（脚本名称），所以我们检查是否有4个参数
        logger.info("Please provide three command-line parameters!")
        sys.exit(1)  # 退出程序，并返回错误代码1

    # 获取命令行参数
    
    projects_path = sys.argv[1]
    tools_path = sys.argv[2]
    saves_path = sys.argv[3]
    projects_list = os.listdir(projects_path)
    for proname in projects_list:
        save_path = saves_path +"/"+proname
        project_path = projects_path+"/"+proname
        autogetsboms = AutoGetSboms(project_path,tools_path,save_path,saves_path)
        autogetsboms.timelist["project"]=project_path
        autogetsboms.get_maven_tree()
        autogetsboms.get_cdxgen()
        autogetsboms.get_syft()
        autogetsboms.get_trivy()
        autogetsboms.get_sbom_tool()
        autogetsboms.get_spdxsbom()
        autogetsboms.sca_auto()
        print(autogetsboms.timelist)
        np.save(save_path+"/"+proname+".npy", autogetsboms.timelist)


