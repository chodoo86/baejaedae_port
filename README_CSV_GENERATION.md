# CSV 데이터 생성 가이드

물류 관련 CSV 데이터를 생성하기 위한 Python 스크립트가 준비되어 있습니다.

## 실행 방법

터미널에서 다음 명령어를 실행하세요:

```bash
python create_csv_files.py
```

또는

```bash
py create_csv_files.py
```

## 생성될 파일

1. **orders.csv** - 주문 데이터 (3,000~4,000행, 8개 컬럼)
2. **shipments.csv** - 배송 데이터 (3,000~4,000행, 8개 컬럼)
3. **warehouse_inventory.csv** - 창고 재고 데이터 (2,000~3,000행, 7개 컬럼)

## 필요 라이브러리

Python 표준 라이브러리만 사용하므로 별도 설치가 필요하지 않습니다:
- csv
- random
- datetime


