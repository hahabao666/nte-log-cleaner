# NTE Log Cleaner

异环游戏日志清理工具 - 批量扫描并清理Neverness To Everness游戏相关日志文件

## 功能特性

- 🎯 **精准扫描**：自动扫描异环游戏相关目录
- 📝 **智能识别**：自动识别.log格式的日志文件
- 🛡️ **安全防护**：避免误删脚本自身文件
- 📊 **结果反馈**：详细显示扫描和删除结果
- 📦 **一键启动**：提供批处理文件，双击即可运行

## 支持目录

工具会自动扫描以下目录：
1. `C:\Program Files\Neverness To Everness`
2. `C:\Users\xxx\AppData\Local\HT`
3. `C:\Users\xxx\AppData\Local\NTEGame`

## 使用方法

### 方法一：一键启动（推荐）

1. 双击运行 `start.bat` 文件
2. 工具会自动扫描日志文件
3. 确认后输入 `Y` 开始删除
4. 完成后按任意键退出

### 方法二：命令行运行

```bash
python log_cleaner.py
```

## 注意事项

⚠️ **重要提示**：
- 删除的文件无法恢复，请谨慎操作
- 默认只会删除.log格式的日志文件
- 请确保有足够的文件系统权限
- 建议定期清理日志以节省磁盘空间

## 自定义配置

如果需要修改扫描目录，可以编辑 `log_cleaner.py` 文件中的 `SCAN_DIRS` 列表：

```python
SCAN_DIRS = [
    r"C:\你的游戏目录1",
    r"C:\你的游戏目录2"
]
```

## 系统要求

- Windows 7/8/10/11
- Python 3.x
- 管理员权限（可选，用于访问系统目录）

## License

MIT

---

# NTE Log Cleaner

Neverness To Everness Game Log Cleaner - Batch scan and clean game-related log files

## Features

- 🎯 **Precise Scanning**: Automatically scan Neverness To Everness game directories
- 📝 **Smart Recognition**: Automatically identify .log format log files
- 🛡️ **Security Protection**: Avoid accidental deletion of the script itself
- 📊 **Result Feedback**: Detailed scan and deletion results
- 📦 **One-click Launch**: Batch file provided for double-click execution

## Supported Directories

The tool automatically scans the following directories:
1. `C:\Program Files\Neverness To Everness`
2. `C:\Users\xxx\AppData\Local\HT`
3. `C:\Users\xxx\AppData\Local\NTEGame`

## Usage

### Method 1: One-click Launch (Recommended)

1. Double-click `start.bat` to run
2. The tool will automatically scan for log files
3. Enter `Y` to confirm deletion
4. Press any key to exit after completion

### Method 2: Command Line

```bash
python log_cleaner.py
```

## Notes

⚠️ **Important Warning**:
- Deleted files cannot be recovered, please operate with caution
- Only .log format files will be deleted by default
- Ensure sufficient file system permissions
- Regular log cleaning is recommended to save disk space

## Custom Configuration

To modify scan directories, edit the `SCAN_DIRS` list in `log_cleaner.py`:

```python
SCAN_DIRS = [
    r"C:\Your\Game\Directory1",
    r"C:\Your\Game\Directory2"
]
```

## System Requirements

- Windows 7/8/10/11
- Python 3.x
- Administrator privileges (optional, for accessing system directories)

## License

MIT