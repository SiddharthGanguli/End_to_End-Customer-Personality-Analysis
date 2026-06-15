import os
from pathlib import Path
import logging

project="Personality_Analysis"

log_dir='logs'
log_file=os.path.join(log_dir,'template.log')
os.makedirs(log_dir,exist_ok=True)

# define logger 
logger=logging.getLogger(__name__)
logger.setLevel(logging.INFO)

# formatter 
formatter = logging.Formatter("%(asctime)s - %(levelname)s - %(name)s - %(message)s")

# console handler 
console_handler = logging.StreamHandler()
console_handler.setFormatter(formatter)

# file handler 
file_handler = logging.FileHandler(log_file)
file_handler.setFormatter(formatter)


# add handlers
logger.addHandler(console_handler)
logger.addHandler(file_handler)


list_of_files = [ 
    f'src/{project}/__init__.py',

    f'src/{project}/entity/__init__.py',
    f'src/{project}/entity/entity.py',

    f'src/{project}/config/__init__.py',
    f'src/{project}/config/config.py',

    f'src/{project}/components/__init__.py',
    f'src/{project}/components/data_ingestion.py',
    f'src/{project}/components/data_validation.py',
    f'src/{project}/components/data_preprocessing.py',
    f'src/{project}/components/model_training.py',
    f'src/{project}/components/model_evaluation.py',


    f'src/{project}/pipeline/__init__.py',
    f'src/{project}/pipeline/pipeline_01_data_ingestion.py',
    f'src/{project}/pipeline/pipeline_02_data_validation.py',
    f'src/{project}/pipeline/pipeline_03_data_preprocessing.py',
    f'src/{project}/pipeline/pipeline_04_model_training.py',
    f'src/{project}/pipeline/pipeline_05_model_evaluation.py',

    f'src/{project}/utils/__init__.py',
    f'src/{project}/utils/common.py',

    "notebooks/.gitkeep",

    'logging_/logger_.py',
    'config/config.yaml',
    'config/params.yaml',

    'data/raw/.gitkeep',
    'data/processed/.gitkeep',

    'main.py',
    'setup.py',
    'requirements.txt',
    'README.md',

    ".github/workflows/ci.yaml"



]

for file_path in list_of_files:

    file_path=Path(file_path)
    file_dir,file_name =os.path.split(file_path)

    if file_dir:
        os.makedirs(file_dir,exist_ok=True)
        logger.info(f"{file_dir} is created ")
    if not file_path.exists():
        file_path.touch()
        logger.info(f"{file_path} file created ")