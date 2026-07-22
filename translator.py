import os

DICTIONARY_FILE = 'additional_files/dictionary.txt'

def read_dictionary(filename: str) -> list:
    """ Reads the text file and returns the data as a list of dictionaries """
    dictionary_array: list = []
    try:
        with open(filename, 'r', encoding='utf=8') as file:
            