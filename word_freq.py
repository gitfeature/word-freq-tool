#!/usr/bin/env python3
"""统计文本文件中单词出现的频率，输出 top 10 最常见的单词"""

import sys
import re
from collections import Counter

def read_file(filepath):
    """读取文件内容"""
    with open(filepath, 'r', encoding='utf-8') as f:
        return f.read()

def extract_words(text):
    """提取所有单词（忽略标点，转小写）"""
    words = re.findall(r"[a-zA-Z]+", text.lower())
    return words

def count_words(words):
    """统计单词频率"""
    return Counter(words)

def main():
    if len(sys.argv) != 2:
        print(f"用法: python {sys.argv[0]} <文本文件路径>")
        sys.exit(1)

    filepath = sys.argv[1]

    try:
        text = read_file(filepath)
    except FileNotFoundError:
        print(f"错误: 文件 '{filepath}' 未找到")
        sys.exit(1)
    except Exception as e:
        print(f"错误: 读取文件失败 - {e}")
        sys.exit(1)

    words = extract_words(text)
    counter = count_words(words)

    print(f"\n文件: {filepath}")
    print(f"总单词数: {len(words)}")
    print(f"不同单词数: {len(counter)}")
    print("\n" + "=" * 40)
    print("Top 10 最常见的单词:")
    print("=" * 40)

    for rank, (word, count) in enumerate(counter.most_common(10), 1):
        print(f"{rank:2}. {word:<20} {count:>6} 次")

if __name__ == "__main__":
    main()
