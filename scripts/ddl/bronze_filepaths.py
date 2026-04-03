from pathlib import Path

script_directory = Path(__file__).resolve().parent
BASE_PATH = script_directory.parent.parent / "datasets"


def get_file_paths(dir=BASE_PATH):
    file_paths = {}

    for file in dir.glob('**/*.csv'):
        file_name = str(file).split('/')[-1].lower().replace('.csv', '')
        source_system = str(file).split('/')[-2].replace('source_', '')
        table_name = source_system + '_' + file_name
        file_paths[table_name] = file

    return file_paths
