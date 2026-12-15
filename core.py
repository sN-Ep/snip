import curl_cffi 
import zlib
import struct
import re


class Faser:
    def __init__(self,url:str,options:dict)->None:
        self.url = url #usr for zip file
        self.opt = options #options for tool
        self.details = {
            "Count":0,
            "file":[],
            "Size":0
        } #return dict
    def fetch(self,offset:int|None=None,end:int|None=None)->bool:
        pass 
    def check(self,url:str):
        if re.findall('((http|https|ftp)[A-Za-z0-9_:/.?=%-]+)',url) == []:
            print("Url Not Valid Pleace Check it.")
            return 0
        else:

