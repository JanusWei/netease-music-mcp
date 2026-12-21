# 网易云音乐 MCP（Windows 个人备份）

包含搜索、歌单导入、官方客户端播放控制和个人音乐云盘只读查询。附本地使用的 PyNCM 源码（上游 mos9527/pyncm）。不含账号、登录数据、个人歌单或一次性整理脚本。

## 安装

在本目录运行：

```powershell
py -3.12 -m venv venv
.\venv\Scripts\python.exe -m pip install -r requirements.txt
```

MCP 客户端使用 stdio，命令指定本目录下 venv\Scripts\python.exe 的绝对路径，参数依次为 `-I` 和 `run.py` 的绝对路径。首次使用调用 `cloud_music_login`，使用手机网易云音乐扫码。登录状态保存在 data 目录，请勿上传。

## 云盘

`cloud_music_drive` 的 `limit=0` 仅查询数量和容量；默认每页 30，最大 100。将返回的 `next_offset` 作为下一页 `offset`，直至为空。容量单位为字节。
