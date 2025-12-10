const { contextBridge, ipcRenderer } = require('electron');

// 暴露安全的 API 给渲染进程
contextBridge.exposeInMainWorld('electronAPI', {
  // 读取文件
  readFile: (filePath) => ipcRenderer.invoke('read-file', filePath),
  
  // 获取文件 URL
  getFileUrl: (filePath) => ipcRenderer.invoke('get-file-url', filePath),
  
  // 监听文件选择事件
  onFileSelected: (callback) => {
    ipcRenderer.on('file-selected', (event, data) => callback(data));
  },
  
  // 移除监听器
  removeFileSelectedListener: () => {
    ipcRenderer.removeAllListeners('file-selected');
  }
});
