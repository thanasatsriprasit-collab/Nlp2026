
# library
import os         #2
import pythainlp  #3
import re         #4
import json       #5
import numpy as np
import collections
from typing import List, Dict, Tuple, Optional, Set
from dataclasses import dataclass, field    #9
from datetime import datetime               #10
# section 0: Dataset
BASE_DIR = "/content/"
_parent = os.path.dirname(BASE_DIR)
DATA_PATH = (
    os.path.joint(BASE_DIR, 'data',"procesdded","thai_ip_corpus.json")
    if os.path.isdir(os.path.join(BASE_DIR, 'data'))
    else os.path.join(_parent, 'data',"procesdded","thai_ip_corpus.json")
)

def load_legal_corpus(file_path: str) -> Tuple[List[str],Dict]:
  if not os.path.exists(file_path):
    print(f"ไม่พบไฟล์ที่:{file_path}")
    print(f"ให้รับ แนือำพะ_to_jason.py")


print("data path set")