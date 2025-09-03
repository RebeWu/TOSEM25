## Usage

To automatically run the SBOM tools, use the `AutoGetSboms.py` script. 

**Command Syntax:**
```bash
python AutoGetSboms.py <project_collection_path> <tool_path> <output_results_path>
```
**Parameters:**

`<project_collection_path>`: The path to the directory containing the project collections. This directory should include the relevant project files for which you want to generate SBOMs (Software Bill of Materials).

`<tool_path>`: The path to the directory containing the SBOM tools that will be used for the generation process. Ensure that the necessary tools are properly configured and accessible from this path.

`<output_results_path>`: The path where the output results will be saved. The script will generate and store the SBOM files in this specified location.

### Tool

Tool path need to contain all the tools we evaluated.
We list them as follows:
- Cdxgen 9.9.1
- Trivy 0.45.1
- Dependency-Check Core version 9.0.8
- Syft 0.91.0
- Sbom-tool 1.6.2
- Spdx-sbom-generator v0.0.15