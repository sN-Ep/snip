class colr:
  END  = '\033[0m'
  BOLD = '\033[01m'
  UNDERLINE = '\033[04m'
  DISABLE = '\033[02m'
  REVERSE = '\033[07m'
  STRIKETHROUGH = '\033[08m'
  INVISIBLE = '\033[08m'
  GREEN = '\033[32m'
  RED  = '\033[31m'
  YELLOW = '\033[93m'
  BLACK = '\033[30m'
  ORANGE = '\033[32m'
  PURPULE = '\033[35m'
  CYAN = '\033[36m'
  LIGHTGRAY = '\033[37m'
  DARKGRAY = '\033[90m'
  LIGHTRED = '\033[91m'
  LIGHTGREEN = '\033[92m'
  LGHTBLUE = '\033[94m'
  BLUE = '\033[34m'
  PINK = '\033[95m'
  LIGHTCYAN = '\033[96m'
  BLACKBACK = '\033[40m'
  REDBACK = '\033[41m'
  GREENBACK = '\033[42m'
  ORANGEBACK = '\033[43m'
  BLUEBACK = '\033[44m'
  PURPULEBACK = '\033[45m'
  CYANBACK = '\033[46m'
  LIGHTGRAYBACK = '\033[47m'

class View:
    def __init__(self)->None:
        pass
    def info(self,msg:str|None=None,net:str|None=None)->None:
        print(f"{colr.BLUE}[{net}]{colr.END} {colr.BOLD}{msg}{colr.END}")
    def warning(self,msg:str|None=None,net:str|None=None)->None:
        print(f"{colr.YELLOW}[{net}]{colr.END} {colr.BOLD}{msg}{colr.END}")
    def error(self,msg:str|None=None,net:str|None=None)->None:
        print(f"{colr.RED}[{net}]{colr.END} {colr.BOLD}{msg}{colr.END}")
    def site(self,site_name):
        print(f"{colr.GREEN}{site_name}{colr.END}")
    def sucess(self,msg:str|None=None,net:str|None=None)->None:
        print(f"{colr.GREEN}[{net}]{colr.END} {colr.BOLD}{msg}{colr.END}")
    def spec(self,msg:str|None=None,net:str="spec"):
        print(f"{colr.REDBACK}[{net}]{colr.END} {msg}")
