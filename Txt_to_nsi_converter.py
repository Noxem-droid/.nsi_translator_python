"""
A little translator from .txt to .nsi file (just a bunch of number corresponding to character, more like a encode script) by Noxem 2026
https://github.com/Noxem-droid/.nsi_translator_python
"""

import sys
import os
from pathlib import Path

file_destination_format = ".nsi"

is_file_to_read = 0

file_destination = sys.argv[1]
file_to_convert = sys.argv[2]
if len(sys.argv) == 4:
    file_to_read = sys.argv[3]
    file_to_read_path = Path(file_to_read)
    if os.path.isfile(file_to_read) != True:
        assert False, ("The file does not exist")
    if file_to_read_path.suffix.lower() != ".nsi":
        assert False, ("The file is not .nsi")
    file_destination_format = ".txt"
    file_to_read = open(file_to_read, "r")
    index_to_convert = file_to_read.read()
    is_file_to_read = 1


file_destination = open(file_destination + file_destination_format , "w")
if file_to_convert != "__":
    file_to_convert = open(file_to_convert, "r")
    text_to_convert = file_to_convert.read()


charList = "!\"#$%&'()*+,-./0123456789:;<=>?@ABCDEFGHIJKLMNOPQRSTUVWXYZ[\\]^_`abcdefghijklmnopqrstuvwxyz{|}~ \n"

def ascii_to_index(char):
    """
    (in): str
    (out): str
    find the index of the caracter using the 95 + 2 printable ascii character and return it as a str
    """
    for i in range(len(charList)):
        if char == charList[i]:
            return str(i)

    assert False, ("The caracter isn't in the 95 + 2 printable ascii character list")
    return 0

def index_to_ascii(index):
    """
    (in): int
    (out): str
    Find the ascii character associated with this index
    """
    return charList[index]

def txt_to_index(text):
    """
    (in): str
    (out): str
    Find the index of all the caracters in a text
    """
    txt_index  = ""

    for char in text:
        txt_index += ascii_to_index(char) + " "

    return txt_index

def index_to_txt(file_content):
    """
    (in): str
    (out): str
    Translate back index to ascii character
    """
    txt = ""

    for index in range(len(file_content) - 1):
        if file_content[index + 1] == " ":
            txt += index_to_ascii(int(file_content[index - 1] + file_content[index]))

    return txt

def convert_method():
    """
    (in):
    (out):
    Select the correct converting method
    """
    
    if is_file_to_read == 1 :
        return 1
    elif is_file_to_read == 0:
        return 0

if convert_method() == 1:
    file_destination.write(index_to_txt(index_to_convert))
    file_destination.close()
elif convert_method() == 0:
    file_destination.write(txt_to_index(text_to_convert))
    file_destination.close()

