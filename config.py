from dataclasses import dataclass
from dotenv import load_dotenv
import os
import requests
load_dotenv()

SESSION = os.environ["SESSION"]

def load_input(day):
    res = requests.get(f"https://adventofcode.com/2025/day/{day}/input", cookies={'session': SESSION})
    return res.text