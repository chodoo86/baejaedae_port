#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""CSV 생성 스크립트 실행 래퍼"""
import sys
import os

# 현재 디렉토리에 generate_csv_direct.py가 있는지 확인
if os.path.exists('generate_csv_direct.py'):
    # 파일 내용을 읽어서 실행
    with open('generate_csv_direct.py', 'r', encoding='utf-8') as f:
        code = f.read()
    exec(code)
else:
    print("오류: generate_csv_direct.py 파일을 찾을 수 없습니다.")
    sys.exit(1)


