import os
from pathlib import Path
import sys
# set the environment variable to the config file to current directory

os.environ["CONFIG_FILE"] = str("/workspaces/pipeline-1/config.yml")

from Docs2KG.digitization.image.pdf_docling import PDFDocling
from Docs2KG.kg_construction.layout_kg.layout_kg import LayoutKGConstruction
from Docs2KG.kg_construction.semantic_kg.ner.ner_spacy_match import NERSpacyMatcher
from Docs2KG.utils.config import PROJECT_CONFIG



if __name__ == "__main__":

    from Docs2KG.utils.config import PROJECT_CONFIG
    pdf_path = (
            PROJECT_CONFIG.data.input_dir / "invoice1.pdf"
            # PROJECT_CONFIG.data.input_dir
    )  # path to the pdf file or any other format

    #print(f"Input dir: {PROJECT_CONFIG.data.input_dir}")
    #print(f"Output dir: {PROJECT_CONFIG.data.output_dir}")
    #print(f"PDF path: {pdf_path}")
    #print(f"PDF path type: {type(pdf_path)}")
    #processor = PDFDocling(file_path=pdf_path)
    #print(f"Processor filename: {processor.filename}")
    #print(f'{processor = }')
    #input()
    #print(f"Processor output_dir property: {processor.output_dir}")

    # digitization for PDF
    processor = PDFDocling(file_path=pdf_path)  
    print(f"{pdf_path}")
    #sys.exit(0)

    processor.process()  # process the pdf file
    # knowledge graph construction
    project_id = "wamex"  # project id
    md_files = (
            PROJECT_CONFIG.data.output_dir
            / "invoice1"
            / "PDFDocling"
            / "invoice1.md"
    )  # path to the markdown file which is generated from the pdf
    layout_kg_construction = LayoutKGConstruction(
        project_id
    )  # initialize the layout kg construction
    layout_kg_construction.construct(
        [{"content": md_files.read_text(), "filename": md_files.stem}]
    )  # construct the layout kg
    example_json = (
            PROJECT_CONFIG.data.output_dir
            / "projects"
            / project_id
            / "layout"
            / "invoice1.json"
    )  # path to the layout kg json file
    # entity extraction with NER spacy matcher given an entity list
    entity_extractor = NERSpacyMatcher(project_id)
    entity_extractor.construct_kg([example_json])

