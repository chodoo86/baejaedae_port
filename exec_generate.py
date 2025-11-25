#!/usr/bin/env python
# -*- coding: utf-8 -*-
import sys
import os

# generate_csv_direct.py의 main 함수를 직접 import하고 실행
try:
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from generate_csv_direct import main
    main()
except Exception as e:
    print(f"오류 발생: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)


