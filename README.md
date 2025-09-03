# TOSEM25-118
Artifact repository for the paper "More Than Meets the Eye: On Evaluating SBOM Tools In Java" for ACM Transactions on Software Engineering and Methodology (TOSEM). The file is organized as follows:
```
├── LICENSE

├── README.md

├── Section3_Tool_Selection
│   ├── AutoGetSboms.py               # Script for automatically generating SBOMs.
│   └── readme.md                     # Documentation for tools selection.

├── Section4_Preliminary_data
│   ├── DL_Projects.csv               # Dataset of dynamic loading components.
│   ├── Import_Methods_Distribution.json # Distribution of import methods across projects.
│   ├── Manul_BTI_Project.json        # Manual import components of BTI projects.
│   ├── SCI_Projects.csv              # Dataset of source code integration (SCI) projects.
│   └── readme.md                     # Documentation for preliminary data.

├── Section5_Evaluation_benchmark
│   ├── C1_Evaluation_Dataset
│   │   ├── C1_GitHub_Repos.txt       # List of GitHub repositories for C1 evaluation.
│   │   └── C1_Groundtruth            # Ground truth data for C1 evaluation.
│   
│   ├── C2_Evaluation_Dataset         # List of GitHub repositories for C2 evaluation.
│   
│   ├── C3_Evaluation_Dataset
│   │   ├── C3_Groundtruth            # Ground truth data for C3 evaluation.
│   │   └── C3_project
│   │       ├── C3_BTI.txt            # List of BTI projects for C3.
│   │       ├── C3_DL                 # Directory for java projects related to C3.
│   │       └── C3_SCI                # Directory for SCI projects related to C3.
│   
│   └── DataSelection
│       ├── C1_BTI_Projects.txt       # Text file of BTI project selections for C3.
│       ├── C1_Build_Successful_Projects.txt # List of projects that built successfully for C1 evaluation.
│       ├── C1_Selected_Projects.txt  # List of projects selected for C1 evaluation.
│       ├── C3_BTI_10.txt             # List of ten selected BTI projects for C3.
│       ├── Maven_Project_Locations.json # JSON of Maven project locations.
│       ├── random4C1.py              # Script for random selection from C1 projects.
│       ├── random4C3.py              # Script for random selection from C3 projects.
│       └── top2000.csv               # Top 2000 project dataset.

├── Section6_Results
│   ├── C1_Evaluation_Data
│   │   ├── C1_SBOM                   # Directory containing SBOM files for C1.
│   │   └── C1_SBOM_Parser_Temp       # Parsing files for SBOM data.
│   
│   ├── C2_Evaluation_Data            # Directory containing Evaluation Data for C2.
│   
│   ├── C3_Evaluation_Data
│   │   ├── C3_SBOM                   # Directory containing SBOM files for C3.
│   │   └── C3_SBOM_Parser_Temp       # Parsing files for SBOM data.
│   
│   ├── ReplicationCode
│   │   ├── C1
│   │   │   ├── CAC.py                # Code for evaluating Component Detection Effectiveness for C1.
│   │   │   ├── CAD.py                # Code for evaluating Dependence Detection Effectiveness for C1.
│   │   │   ├── ExtractInfo.py        # Code for extracting information from C1 SBOMs.
│   │   │   ├── end_out               # Directory for output files related to C1.
│   │   │   └── endout.zip            # Compressed output files for C1 evaluation.
│   │   ├── C2
│   │   │   └── time.py               # Script for timing evaluations in C2.
│   │   └── C3
│   │       ├── CAC.py                # Code for evaluating Component Detection Effectiveness for C3.
│   │       ├── CAD.py                # Code for evaluating Dependence Detection Effectiveness for C3.
│   │       ├── ExtractInfo.py        # Code for extracting information from C3 SBOMs.
│   │       └── end_out               # Directory for output files related to C3.
│   
│   ├── Results
│   │   ├── C1_Component.csv          # CSV results for C1 component evaluations.
│   │   ├── C1_Dependency.csv         # CSV results for C1 dependency evaluations.
│   │   ├── C2_TIME.csv               # CSV results for timing evaluations in C2.
│   │   ├── C3_Component.csv          # CSV results for C3 component evaluations.
│   │   └── C3_Dependency.csv         # CSV results for C3 dependency evaluations.
│   
│   └── readme.md                     # Documentation for the evaluation benchmark section.
```


## Directory Overview

### Section 3: Tool Selection
- **Section3_Tool_Selection**: This section contains tools for generating Software Bill of Materials (SBOM).
  - **AutoGetSboms.py**: A script for automatically generating SBOMs, streamlining the SBOM acquisition process.
  - **readme.md**: Documentation for the tool selection section, explaining the purpose and usage of the tools.

### Section 4: Preliminary Data
- **Section4_Preliminary_data**: Provides preprocessed datasets related to java projects.
  - **DL_Projects.csv**: A dataset of dynamic loading components, detailing various java projects.
  - **Import_Methods_Distribution.json**: Distribution of import methods across projects, useful for analyzing implementation strategies.
  - **Manul_BTI_Project.json**: Manual imports of BTI project components, capturing the characteristics of these projects.
  - **SCI_Projects.csv**: A dataset of Source Code Integration (SCI) projects, providing basic information about these projects.
  - **readme.md**: Documentation for the preliminary data section, explaining the content and usage of the datasets.

### Section 5: Evaluation Benchmark
- **Section5_Evaluation_benchmark**: This section includes various datasets and results for evaluation benchmarks.
  - **C1_Evaluation_Dataset**: Contains GitHub repositories and ground truth data related to C1 evaluation.
    - **C1_GitHub_Repos.txt**: A list of GitHub repositories used for C1 evaluation, serving as foundational data.
    - **C1_Groundtruth**: Ground truth data for C1 evaluation, providing standard references for evaluation.
  - **C2_Evaluation_Dataset**: A list of GitHub repositories specifically for C2 evaluation.
  - **C3_Evaluation_Dataset**: Contains ground truth data and project information related to C3 evaluation.
    - **C3_Groundtruth**: Ground truth data for C3 evaluation, used as a standard reference.
    - **C3_project**: Contains project data related to C3.
      - **C3_BTI.txt**: A list of BTI projects used for C3 evaluation.
      - **C3_DL**: A directory for java projects related to C3, collecting relevant java resources.
      - **C3_SCI**: A directory for SCI projects related to C3, documenting relevant information.
  - **DataSelection**: Contains CSV files and scripts for selecting projects relevant to the evaluation.
    - **C1_BTI_Projects.txt**: Records selected BTI projects for C1 evaluation.
    - **C1_Build_Successful_Projects.txt**: A list of projects that built successfully, used for C1 evaluation.
    - **C1_Selected_Projects.txt**: A list of selected projects for C1 evaluation, serving as the base dataset.
    - **C3_BTI_10.txt**: A list of ten selected BTI projects for C3 evaluation.
    - **Maven_Project_Locations.json**: A JSON file containing the locations of Maven projects, providing project location information.
    - **random4C1.py**: A script for random selection of C1 projects, enhancing diversity in project selection.
    - **random4C3.py**: A script for random selection of C3 projects, increasing randomness in evaluation samples.
    - **top2000.csv**: A dataset of the top 2000 projects, serving as a foundation for evaluation.
### Section6_Results
This section presents the results from the evaluations conducted on C1, C2, and C3.
- **C1_Evaluation_Data**: 
  - **C1_SBOM**: A directory housing SBOM files specific to C1 evaluation.
  - **C1_SBOM_Parser_Temp**: Temporary files used for parsing SBOM data related to C1.
- **C2_Evaluation_Data**: Directory containing evaluation data for C2.
- **C3_Evaluation_Data**:
  - **C3_SBOM**: Directory for SBOM files related to C3 evaluation.
  - **C3_SBOM_Parser_Temp**: Temporary files used for parsing SBOM data for C3.
  - **ReplicationCode**: Contains source code needed for replicating evaluation results, organized by evaluation sections.
    - **C1**: Code and outputs related to C1 evaluation.
      - **CAC.py**: Code for evaluating Component Detection Effectiveness for C1.
      - **CAD.py**: Code for evaluating Dependence Detection Effectiveness for C1.
      - **ExtractInfo.py**: Code for extracting information from C1 SBOMs.
      - **end_out**: Directory for output files related to C1.
      - **endout.zip**: Compressed output files for C1 evaluation.
    - **C2**: Code related to C2 evaluation.
      - **time.py**: Script for timing evaluations in C2.
    - **C3**: Code and outputs related to C3 evaluation.
      - **CAC.py**: Code for evaluating Component Detection Effectiveness for C3.
      - **CAD.py**: Code for evaluating Dependence Detection Effectiveness for C3.
      - **ExtractInfo.py**: Code for extracting information from C3 SBOMs.
      - **end_out**: Directory for output files related to C3.
  - **Results**: Contains CSV files for evaluation results.
    - **C1_Component.csv**: CSV results for component evaluations in C1.
    - **C1_Dependency.csv**: CSV results for dependency evaluations in C1.
    - **C2_TIME.csv**: CSV results for timing evaluations in C2.
    - **C3_Component.csv**: CSV results for component evaluations in C3.
    - **C3_Dependency.csv**: CSV results for dependency evaluations in C3.
  - **readme.md**: Documentation for the evaluation benchmark section, explaining the evaluation methods and results.
