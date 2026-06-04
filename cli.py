import argparse
import sys

from tasks.classify import classify_file
from tasks.extract import extract_message
from tasks.summarize import summarize_file


def main():
    parser = argparse.ArgumentParser(
        prog="ai-cli",
        description="A CLI tool powered by DeepSeek API"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    classify_parser = subparsers.add_parser("classify", help="批量文本分类")
    classify_parser.add_argument("input", help="源文件(txt、csv、xls、xlsx)")
    classify_parser.add_argument("--labels", required=True, help="以逗号分隔的标签")

    extract_parser = subparsers.add_parser("extract", help="关键信息提取")
    extract_parser.add_argument("input", help="源文本，可以是一段话或者一个txt文件")
    extract_parser.add_argument("--schema", required=True, help="JSON Schema")

    summarize_parser = subparsers.add_parser("summarize", help="文章摘要提取")
    summarize_parser.add_argument("input", help="源文本,txt文件")

    args = parser.parse_args()

    try:
        if args.command == "classify":
            result = classify_file(args.input, args.labels)
            print(result)
        elif args.command == "extract":
            result = extract_message(args.input, args.schema)
            print(result)
        elif args.command == "summarize":
            result = summarize_file(args.input)
            print(result)

    except Exception as e:
        print(f"[ERROR] {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()