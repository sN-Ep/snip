import requests
import zlib
import struct
import re
from sys import exit
from urllib.parse import urljoin
from view import View

class Faser:
    def __init__(self,url:str,timeout:int|None=5,tryCount:int|None=5,isRedirect:bool|None=False,maxRcount:int|None=10,verbose:bool=False,quiet:bool=False)->None:
        self.url = url #usr for zip file
        self.verbose = verbose
        self.userAgent = "snip-v1.0.0"# use for request  as userAgent
        self.maxRcount = maxRcount
        self.quiet = quiet
        self.fullSize = 0
        self.view = View()
        self.cType = None
        self.fileSucess = False # to use terminte recurretion if it have redirect
        self.timeout = timeout #for universal time out for request
        self.tryCount = tryCount #maximum try count when it failed
        self.chunkCount = 0 # to meshure if full file downloaded
        self.rCount = 0 # track how much redirected if it too high stop immeditly
        self.isRedirect = isRedirect # check user like to redirect follow or nor
        self.tried = 0 # to track how much tried failed attempt
        self.details = {
            "Count":0,
            "file":[],
            "Sizes":[],
            "Size":0
        } #return dict
    def fetch(self,url:str|None=None,offset:int|None=None,end:int|None=None,fileName:str|None=None)->int: # method for fetch data from url with spesific startt and end
        url = self.url if url is None else url# this is for recurtion use 
        if end != None: # check if it have start and end if it not download zip file is too small download full zip file
            headers={
                "User-Agent":f"{self.userAgent}"
            }# headers for use to requests 
            headers.update({"Range":f"bytes=-{end}"}) if offset is None else headers.update({"Range":f"bytes={offset}-{end}"})
            offset = 0 if offset is None else offset
            while True:# loop to try when it failed
                try:
                    if not self.quiet: self.view.info(f"Requesting from:{url}","*")
                    head = requests.head(url,timeout=self.timeout)
                    self.fullSize = head.headers.get("Content-Length")
                    self.fullSize = 0 if self.fullSize is None else int(self.fullSize)
                    headHeaders = head.headers 
                    headCookies = head.cookies
                    if head.is_redirect and self.isRedirect: # if it redirect and user metion folloe redirect then use recurrtion to follow redirect
                        location = headHeaders.get("location")
                        redirectUrl = urljoin(url,location)
                        if location is None:
                            if not self.quiet: self.view.error("Redirect Location Can Not Found!","*")
                            return 4
                        if self.rCount >= self.maxRcount: # check maximum redirect count exseded
                            if not self.quiet: self.view.warning(f"Ditect {self.rCount} times Redirect! Exiting..!","*")
                            return 3# if it return non zero value 
                        self.rCount += 1#increce recurrention count by one
                        self.fetch(url=redirectUrl,offset=offset,end=end,fileName=fileName) #recurrtion call with recution url
                    if self.fileSucess or self.rCount >= 10: #check if file sucess and count is no more than 10
                        if not self.quiet: self.view.sucess(f"File :{fileName} downloaded Sucess","*")
                        return 0 # if at leaset one thing true it reteun 0 to break recurrtion
                    req = requests.get(url,timeout=self.timeout,stream=True,headers=headers)# stream request so we can get headers while request do
                    with open(fileName,"ab") as file: # open specfiy filename as append byte
                        for chunk in req.iter_content(1024): # loop trough 1024 chunks to write
                            file.write(chunk) # write chunks to file
                            self.chunkCount += len(chunk) # increse chunk count by length of chunk basically 1024
                    if ((end-offset) <= self.chunkCount) or (self.fullSize <= self.chunkCount): # check if chunk count equal to size of metion 
                        self.fileSucess = True # if it true it mean file fully downloaded
                        return 0 # return zero value to show it scusee and break loop
                except (requests.exceptions.ConnectionError,requests.exceptions.ReadTimeout): # catch if there network error
                    if self.tried != self.tryCount: # try few times before give up
                        self.tried += 1
                    else:
                        raise Exception("Timeout Error") from None
        else:
            return 1
    def check(self,url:str|None=None)->int:
        url = self.url if url is None else url
        if re.findall('((http|https|ftp)[A-Za-z0-9_:/.?=%-]+)',url) == []:
            if not self.quiet: self.view.error("Url Not Valid Pleace Check it.","*")
            return 1
        else:
            return 0
#s = Faser(url="https://updates.cdn-apple.com/2025FallFCS/fullrestores/122-77525/29E86E57-1478-4ABD-BF2F-3CA41EF1CB7E/iPhone_5.5_P3_15.8.8_19H422_Restore.ipsw")
#if not s.fetch(offset=0,end=1024,fileName="first.ipsw"):
#    print("done")
#else:
#    print("false")
