#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
音频歌词同步播放器启动脚本
自动加载指定的音频和歌词文件，并启动本地服务器
"""

import http.server
import socketserver
import webbrowser
import os
import sys
import json
from pathlib import Path

# 默认文件路径
DEFAULT_AUDIO = r"C:\Users\Administrator\Desktop\U4 Workbook Listening and writing B2.m4a"
DEFAULT_LRC = r"C:\Users\Administrator\Desktop\U4 Workbook Listening and writing B2.lrc"

PORT = 8000

class AudioLyricsHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/' or self.path == '/index.html':
            self.send_response(200)
            self.send_header('Content-type', 'text/html; charset=utf-8')
            self.end_headers()
            
            # 读取HTML文件
            html_path = Path(__file__).parent / 'audio-lyrics-player.html'
            with open(html_path, 'r', encoding='utf-8') as f:
                html_content = f.read()
            
            # 注入文件路径信息
            audio_path = Path(DEFAULT_AUDIO)
            lrc_path = Path(DEFAULT_LRC)
            
            # 如果文件存在，转换为相对路径
            import shutil
            current_dir = Path(__file__).parent
            audio_loaded = False
            lrc_loaded = False
            
            if audio_path.exists():
                audio_dest = current_dir / audio_path.name
                if not audio_dest.exists() or audio_dest.stat().st_mtime < audio_path.stat().st_mtime:
                    shutil.copy2(audio_path, audio_dest)
                audio_loaded = True
            
            if lrc_path.exists():
                lrc_dest = current_dir / lrc_path.name
                if not lrc_dest.exists() or lrc_dest.stat().st_mtime < lrc_path.stat().st_mtime:
                    shutil.copy2(lrc_path, lrc_dest)
                lrc_loaded = True
            
            # 在HTML中注入自动加载脚本
            if audio_loaded or lrc_loaded:
                auto_load_script = '<script>\n                    window.addEventListener(\'DOMContentLoaded\', () => {\n'
                
                if audio_loaded:
                    auto_load_script += f"""
                        // 自动加载音频文件
                        fetch('{audio_path.name}')
                            .then(response => response.blob())
                            .then(blob => {{
                                const url = URL.createObjectURL(blob);
                                document.getElementById('audioPlayer').src = url;
                                document.getElementById('status').textContent = '已自动加载音频文件';
                            }})
                            .catch(err => console.error('加载音频失败:', err));
"""
                
                if lrc_loaded:
                    auto_load_script += f"""
                        // 自动加载歌词文件
                        fetch('{lrc_path.name}')
                            .then(response => response.text())
                            .then(text => {{
                                const lrcText = text;
                                lyrics = parseLRC(lrcText);
                                const status = document.getElementById('status');
                                if (status.textContent.includes('音频')) {{
                                    status.textContent = `已自动加载音频和歌词文件 (${{lyrics.length}} 行)`;
                                }} else {{
                                    status.textContent = `已自动加载歌词文件 (${{lyrics.length}} 行)`;
                                }}
                                updateLyricsDisplay(0);
                            }})
                            .catch(err => console.error('加载歌词失败:', err));
"""
                
                auto_load_script += '                    });\n                </script>'
                html_content = html_content.replace('</body>', auto_load_script + '</body>')
            
            self.wfile.write(html_content.encode('utf-8'))
        else:
            # 处理其他文件请求（音频、歌词等）
            super().do_GET()

def main():
    # 检查文件是否存在
    audio_path = Path(DEFAULT_AUDIO)
    lrc_path = Path(DEFAULT_LRC)
    
    if not audio_path.exists():
        print(f"警告: 音频文件不存在: {audio_path}")
        print("请确保文件路径正确，或使用文件选择器手动加载")
    
    if not lrc_path.exists():
        print(f"警告: 歌词文件不存在: {lrc_path}")
        print("请确保文件路径正确，或使用文件选择器手动加载")
    
    # 切换到脚本所在目录
    os.chdir(Path(__file__).parent)
    
    # 启动服务器
    with socketserver.TCPServer(("", PORT), AudioLyricsHandler) as httpd:
        url = f"http://localhost:{PORT}"
        print(f"服务器已启动!")
        print(f"正在打开浏览器: {url}")
        print(f"音频文件: {audio_path.name if audio_path.exists() else '未找到'}")
        print(f"歌词文件: {lrc_path.name if lrc_path.exists() else '未找到'}")
        print("\n按 Ctrl+C 停止服务器")
        
        try:
            webbrowser.open(url)
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\n\n服务器已停止")

if __name__ == '__main__':
    main()
