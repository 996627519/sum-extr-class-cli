智能文本处理工具

包含三个功能
1 文章摘要提取
2 关键信息抽取(支持JSON Schema定义)
3 批量文本分类

用法如下:
首先需要用到LLM的API,此处用的是DeepSeek(如果是其他API请自行替换).
在根目录下创建一个.env文件,并将apikey写入其中,格式为api_key=xxxxxxxxxxx

1. 文章摘要提取
   命令行窗口(windows)下执行 python cli.py summarize xxx.txt  其中xxx.txt为文章文件所在位置
   <img width="1698" height="107" alt="image" src="https://github.com/user-attachments/assets/5ecc8975-35f5-47c5-b7d4-7a9a836cbae2" />

2. 关键信息抽取
   命令行窗口(windows)下执行 python cli.py extract aaa.txt --schema bbb.txt 其中aaa.txt为提取的源文本,bbb.txt为JSON Schema格式
   <img width="1251" height="201" alt="image" src="https://github.com/user-attachments/assets/92e6b8dc-0611-4da5-831d-1ac22db2f712" />

3. 批量文本分类
   命令行窗口(windows)下执行 python cli.py classify xxx.xlsx --labels "aa,bb,cc,dd,ee" [--test_flag "True"] 其中xxx.xlsx为需要分类的文件,支持xls、xlsx、csv、txt格式, --labels后面是限定的类别
   括号中的--test_flag为选填项,如果为true时说明这个xxx.labels是测试用例,第一列是需要分类的文本,第二列是其正确的分类,程序会经过llm分类后再和其正确的分类对比以此来评估置信度
   <img width="1717" height="892" alt="image" src="https://github.com/user-attachments/assets/7f22f477-ce62-4f95-9ea7-608c42ae2c92" />
