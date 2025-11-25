#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Orders 데이터 분석 스크립트
실제 CSV 데이터를 읽어서 통계를 계산합니다.
"""

import pandas as pd
import numpy as np
from datetime import datetime

# 데이터 로드
df = pd.read_csv('data/orders.csv', encoding='utf-8-sig')
df['주문일시'] = pd.to_datetime(df['주문일시'])

print("="*60)
print("Orders 데이터 분석 결과")
print("="*60)

# 기본 정보
print(f"\n전체 행 수: {len(df):,}행")
print(f"컬럼 수: {len(df.columns)}개")
print(f"분석 기간: {df['주문일시'].min().strftime('%Y-%m-%d')} ~ {df['주문일시'].max().strftime('%Y-%m-%d')}")

# 1. 주문 금액 분석
print("\n" + "-"*60)
print("1. 주문 금액 분석")
print("-"*60)
print(f"평균 주문 금액: {df['주문금액'].mean():,.0f}원")
print(f"최소 주문 금액: {df['주문금액'].min():,}원")
print(f"최대 주문 금액: {df['주문금액'].max():,}원")
print(f"중앙값: {df['주문금액'].median():,.0f}원")

# 금액 구간별 분포
amount_ranges = {
    '10만원 미만': (df['주문금액'] < 100000).sum(),
    '10만원 ~ 25만원': ((df['주문금액'] >= 100000) & (df['주문금액'] < 250000)).sum(),
    '25만원 ~ 40만원': ((df['주문금액'] >= 250000) & (df['주문금액'] < 400000)).sum(),
    '40만원 이상': (df['주문금액'] >= 400000).sum()
}
print("\n금액 구간별 분포:")
for range_name, count in amount_ranges.items():
    pct = (count / len(df)) * 100
    print(f"  {range_name}: {count:,}건 ({pct:.1f}%)")

# 2. 주문 수량 분석
print("\n" + "-"*60)
print("2. 주문 수량 분석")
print("-"*60)
print(f"평균 주문 수량: {df['수량'].mean():.1f}개")
print(f"최소 수량: {df['수량'].min()}개")
print(f"최대 수량: {df['수량'].max()}개")

# 3. 배송지역별 주문 현황
print("\n" + "-"*60)
print("3. 배송지역별 주문 현황")
print("-"*60)
region_counts = df['배송지역'].value_counts()
print("\n지역별 주문 건수 (상위 10개):")
for region, count in region_counts.head(10).items():
    pct = (count / len(df)) * 100
    print(f"  {region}: {count:,}건 ({pct:.1f}%)")

# 4. 우선순위별 주문 분포
print("\n" + "-"*60)
print("4. 우선순위별 주문 분포")
print("-"*60)
priority_counts = df['우선순위'].value_counts()
for priority, count in priority_counts.items():
    pct = (count / len(df)) * 100
    print(f"  {priority}: {count:,}건 ({pct:.1f}%)")

# 5. 시간대별 주문 패턴
print("\n" + "-"*60)
print("5. 시간대별 주문 패턴")
print("-"*60)
df['시간'] = df['주문일시'].dt.hour
df['시간대'] = pd.cut(df['시간'], 
                     bins=[0, 12, 18, 24], 
                     labels=['오전 (00:00~12:00)', '오후 (12:00~18:00)', '저녁/밤 (18:00~24:00)'])
time_counts = df['시간대'].value_counts()
for time_range, count in time_counts.items():
    pct = (count / len(df)) * 100
    print(f"  {time_range}: {count:,}건 ({pct:.1f}%)")

# 6. 고객 분석
print("\n" + "-"*60)
print("6. 고객 행동 분석")
print("-"*60)
print(f"전체 고객 수: {df['고객ID'].nunique():,}명")
customer_order_counts = df['고객ID'].value_counts()
print(f"고객당 평균 주문 횟수: {customer_order_counts.mean():.1f}회")
print(f"최고 주문 고객: {customer_order_counts.max()}회")

# 7. 상품 분석
print("\n" + "-"*60)
print("7. 상품 인기도 분석")
print("-"*60)
print(f"전체 상품 수: {df['상품ID'].nunique()}개")
product_counts = df['상품ID'].value_counts()
print(f"평균 주문 횟수: {product_counts.mean():.1f}회")
print("\n인기 상품 Top 10:")
for product, count in product_counts.head(10).items():
    print(f"  {product}: {count}회")

# 8. 월별 주문 트렌드
print("\n" + "-"*60)
print("8. 월별 주문 트렌드")
print("-"*60)
df['월'] = df['주문일시'].dt.month
monthly_counts = df['월'].value_counts().sort_index()
print("\n월별 주문 건수:")
for month, count in monthly_counts.items():
    print(f"  {month}월: {count:,}건")

print("\n" + "="*60)
print("분석 완료!")
print("="*60)


