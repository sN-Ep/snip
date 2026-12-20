import argparse
from core import Faser
from sys import exit

def getArgus():
    parser = argparse.ArgumentParser(prog="snip",epilog="For more details <https://github.com/sn3p/snip>",description="Compress Viwer Over Internet You Can View What Are Inside Of compress File Without Downloading, And You Can Specify What File You Want Download, So You Don't Want Download My Big Files")
    parser.add_argument("URL")
    parser.add_argument("-l","--list",action="store_true",help="Show List Of Content That Zip File Have")
    parser.add_argument("-f","--file",type=str,help="File Name Followed By Extention Like(.zip,.tar)")
    parser.add_argument("-F","--follow-redirect",action="store_true",help="Follow Redirects (Defalt Do not Follow Redirects)")
    parser.add_argument("-t","--timeout",type=int,default=10,help="Timeout For Requests From Seconds")
    parser.add_argument("-r","--Redirect-count",type=int,default=10,help="How Much Times or depth Go In Redirect")
    parser.add_argument("-T","--try-count",type=int,default=5,help="How Much Try Need Before Giveup In Network Failed")
    parser.add_argument("-v","--verbose",action="store_true",help="For Verbose Output")
    parser.add_argument("-p","--path",type=str,help="Specific Path For Downloaded file to save.")
    parser.add_argument("-q","--quiet",action="store_true",help="Silent Do Not Output Anything")
    return parser
def main():
    parser = getArgus()
    args=parser.parse_args()
    faser = Faser(url=args.URL,timeout=args.timeout,tryCount=args.try_count,isRedirect=args.follow_redirect,maxRcount=args.Redirect_count,verbose=args.verbose,quiet=args.quiet)
    if not faser.check():
        faser.fetch(end=1024,fileName="test.text")
    else:
        print("error")
if __name__ == "__main__":
    main()
