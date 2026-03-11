import os

def read_server_files(directory):
    files_data = {}
    if not os.path.exists(directory):
        return files_data
    for fname in os.listdir(directory):
        fpath = os.path.join(directory, fname)
        if os.path.isfile(fpath) and fname.endswith((".txt", ".json", ".csv")):
            with open(fpath, "r", encoding="utf-8") as f:
                files_data[fname] = f.read()
    return files_data
