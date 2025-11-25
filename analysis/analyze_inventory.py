#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Warehouse Inventory 데이터 분석 스크립트
"""

import pandas as pd
import numpy as np
from datetime import datetime

# 데이터 로드
df = pd.read_csv('data/warehouse_inventory.csv', encoding='utf-8-sig')
df['입고일시'] = pd.to_datetime(df['입고일시'])
df['최종출고일시'] = pd.to_datetime(df['최종출고일시'], errors='coerce')

print("="*60)
print("Warehouse Inventory 데이터 분석 결과")
print("="*60)

# 기본 정보
print(f"\n전체 행 수: {len(df):,}행")
print(f"컬럼 수: {len(df.columns)}개")

# 1. 창고 구성 분석
print("\n" + "-"*60)
print("1. 창고 구성 분석")
print("-"*60)
warehouse_counts = df['창고ID'].value_counts()
print(f"전체 창고 수: {df['창고ID'].nunique()}개")
print("\n창고별 재고 건수:")
for warehouse, count in warehouse_counts.items():
    pct = (count / len(df)) * 100
    location = df[df['창고ID'] == warehouse]['창고위치'].iloc[0]
    print(f"  {warehouse} ({location}): {count:,}건 ({pct:.1f}%)")

# 2. 재고 수량 분석
print("\n" + "-"*60)
print("2. 재고 수량 분석")
print("-"*60)
print(f"평균 재고 수량: {df['재고수량'].mean():.1f}개")
print(f"최소 재고: {df['재고수량'].min()}개")
print(f"최대 재고: {df['재고수량'].max()}개")
print(f"중앙값: {df['재고수량'].median():.1f}개")

# 재고 수량 구간별 분포
quantity_ranges = {
    '0개 (품절)': (df['재고수량'] == 0).sum(),
    '1~200개 (낮음)': ((df['재고수량'] > 0) & (df['재고수량'] <= 200)).sum(),
    '201~500개 (보통)': ((df['재고수량'] > 200) & (df['재고수량'] <= 500)).sum(),
    '501~800개 (높음)': ((df['재고수량'] > 500) & (df['재고수량'] <= 800)).sum(),
    '801~1,000개 (매우 높음)': (df['재고수량'] > 800).sum()
}
print("\n재고 수량 구간별 분포:")
for range_name, count in quantity_ranges.items():
    pct = (count / len(df)) * 100
    print(f"  {range_name}: {count:,}건 ({pct:.1f}%)")

# 3. 보관 비용 분석
print("\n" + "-"*60)
print("3. 보관 비용 분석")
print("-"*60)
print(f"평균 보관 비용: {df['보관비용'].mean():,.0f}원")
print(f"최소 보관 비용: {df['보관비용'].min():,}원")
print(f"최대 보관 비용: {df['보관비용'].max():,}원")

# 재고 수량별 평균 보관 비용
print("\n재고 수량별 평균 보관 비용:")
for range_name in quantity_ranges.keys():
    if '0개' in range_name:
        subset = df[df['재고수량'] == 0]
    elif '1~200개' in range_name:
        subset = df[(df['재고수량'] > 0) & (df['재고수량'] <= 200)]
    elif '201~500개' in range_name:
        subset = df[(df['재고수량'] > 200) & (df['재고수량'] <= 500)]
    elif '501~800개' in range_name:
        subset = df[(df['재고수량'] > 500) & (df['재고수량'] <= 800)]
    else:
        subset = df[df['재고수량'] > 800]
    if len(subset) > 0:
        print(f"  {range_name}: {subset['보관비용'].mean():,.0f}원")

# 4. 재고 회전율 분석
print("\n" + "-"*60)
print("4. 재고 회전율 분석")
print("-"*60)
has_outbound = df['최종출고일시'].notna().sum()
no_outbound = df['최종출고일시'].isna().sum()
print(f"출고 기록 있음: {has_outbound:,}건 ({has_outbound/len(df)*100:.1f}%)")
print(f"출고 기록 없음: {no_outbound:,}건 ({no_outbound/len(df)*100:.1f}%)")

# 재고 회전 기간 계산
if has_outbound > 0:
    with_outbound = df[df['최종출고일시'].notna()].copy()
    with_outbound['회전기간'] = (with_outbound['최종출고일시'] - with_outbound['입고일시']).dt.days / 30
    print(f"\n평균 재고 회전 기간: {with_outbound['회전기간'].mean():.1f}개월")
    
    # 회전 속도별 분류
    fast_turnover = (with_outbound['회전기간'] <= 1).sum()
    normal_turnover = ((with_outbound['회전기간'] > 1) & (with_outbound['회전기간'] <= 6)).sum()
    slow_turnover = (with_outbound['회전기간'] > 6).sum()
    
    print("\n재고 회전 속도:")
    print(f"  빠른 회전 (1개월 이내): {fast_turnover:,}건 ({fast_turnover/len(with_outbound)*100:.1f}%)")
    print(f"  일반 회전 (2~6개월): {normal_turnover:,}건 ({normal_turnover/len(with_outbound)*100:.1f}%)")
    print(f"  느린 회전 (7개월 이상): {slow_turnover:,}건 ({slow_turnover/len(with_outbound)*100:.1f}%)")

# 5. 상품별 재고 분포
print("\n" + "-"*60)
print("5. 상품별 재고 분포")
print("-"*60)
print(f"전체 상품 수: {df['상품ID'].nunique()}개")
product_counts = df['상품ID'].value_counts()
print(f"평균 창고 보유 건수: {product_counts.mean():.1f}건")
print(f"최다 보유 상품: {product_counts.max()}개 창고에 보유")

# 창고별 재고 총량
print("\n창고별 총 재고 수량:")
for warehouse in df['창고ID'].unique():
    warehouse_df = df[df['창고ID'] == warehouse]
    total_qty = warehouse_df['재고수량'].sum()
    avg_cost = warehouse_df['보관비용'].mean()
    print(f"  {warehouse}: 총 {total_qty:,}개, 평균 보관비용 {avg_cost:,.0f}원")

print("\n" + "="*60)
print("분석 완료!")
print("="*60)


