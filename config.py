FILE_RULES={
    "图片":[
        ".png",".fig",".bmp",
        ".jpeg",".jpg",".webp",
    ],
    "音频":[
        ".wav",".flac",".mp3"
    ],
    "视频":[
    ".mp4", ".avi", ".mkv", ".mov"
    ],

    "文档": [
        ".pdf", ".doc", ".docx",
        ".txt", ".md"
    ],

    "表格": [
        ".xls", ".xlsx", ".csv"
    ],

    "演示文稿": [
        ".ppt", ".pptx"
    ],
        "压缩文件": [
        ".zip", ".rar", ".7z", ".tar", ".gz"
    ],

    "代码": [
        ".py", ".js", ".java",
        ".cpp", ".html", ".css"
    ],

    "安装程序": [
        ".exe", ".msi", ".dmg"
    ]
}


CATEGORIES = list(FILE_RULES) + ["其他"]
