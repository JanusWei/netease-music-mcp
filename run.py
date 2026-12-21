import sys,os
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root))
os.environ['NETEASE_CLOUD_MUSIC_MCP_DATA_DIR']=str(root/'data')
os.environ['CLOUD_MUSIC_DEBUG_HOST']='127.0.0.1'
os.environ['MCP_LOG_ENABLE']='false'
from cloud_music_mcp import main
main()
