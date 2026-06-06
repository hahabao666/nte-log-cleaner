import os
import sys

# 配置项
SCAN_DIRS = [
    r"C:\Program Files\Neverness To Everness",
    r"C:\Users\xxx\AppData\Local\HT",
    r"C:\Users\xxx\AppData\Local\NTEGame"
]

# 获取脚本自身路径，避免误删
SELF_PATH = os.path.abspath(sys.argv[0])

def is_log_file(file_path):
    """判断是否为日志文件：仅检查文件名包含.log"""
    file_name = os.path.basename(file_path)
    return ".log" in file_name.lower()

def scan_log_files():
    """扫描所有目标目录，返回符合条件的日志文件列表"""
    log_files = []
    
    for dir_path in SCAN_DIRS:
        if not os.path.exists(dir_path):
            print(f"[提示] 目录不存在，已跳过：{dir_path}")
            continue
            
        print(f"[扫描中] {dir_path}")
        for root, _, files in os.walk(dir_path):
            for file in files:
                file_path = os.path.join(root, file)
                
                # 跳过脚本自身
                if os.path.abspath(file_path) == SELF_PATH:
                    continue
                    
                # 检查是否为日志文件
                if is_log_file(file_path):
                    log_files.append(file_path)
    
    return log_files

def delete_log_files(file_list):
    """批量删除日志文件，返回删除成功和失败的数量"""
    success_count = 0
    fail_count = 0
    
    for file_path in file_list:
        try:
            if os.path.exists(file_path):
                os.remove(file_path)
                print(f"[已删除] {file_path}")
                success_count += 1
            else:
                print(f"[已跳过] 文件不存在：{file_path}")
                fail_count += 1
        except Exception as e:
            print(f"[删除失败] {file_path} - 错误：{str(e)}")
            fail_count += 1
    
    return success_count, fail_count

def main():
    print("=" * 60)
    print("异环游戏日志清理工具 v1.0")
    print("=" * 60)
    
    # 扫描日志文件
    print("\n[开始扫描] 正在查找日志文件...")
    log_files = scan_log_files()
    
    if not log_files:
        print("\n[扫描完成] 未找到任何日志文件")
        input("\n按任意键退出...")
        return
    
    # 显示扫描结果
    print(f"\n[扫描完成] 共找到 {len(log_files)} 个日志文件：")
    for i, file_path in enumerate(log_files, 1):
        print(f"  {i}. {file_path}")
    
    # 确认删除
    confirm = input("\n是否确认删除以上所有文件？(Y/N)：").strip().lower()
    if confirm not in ["Y","y", "yes"]:
        print("\n[已取消] 用户取消了删除操作")
        input("\n按任意键退出...")
        return
    
    # 执行删除
    print("\n[开始删除] 正在批量删除日志文件...")
    success, fail = delete_log_files(log_files)
    
    # 显示结果
    print("\n" + "=" * 60)
    print(f"[清理完成] 成功删除 {success} 个文件，失败 {fail} 个文件")
    print("=" * 60)
    input("\n按任意键退出...")

if __name__ == "__main__":
    main()