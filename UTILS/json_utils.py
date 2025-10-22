import json
from pathlib import Path

def json_kaydet(dosya, data):
    """Json dosyası oluşturmak ve kaydetmek için kullanılır"""
    with open(dosya, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)

def json_oku(dosya):
    '''Json dosyasını okumak için kullanılır'''
    with open(dosya, "r", encoding="utf-8") as file:
        veri = json.load(file)
        return veri