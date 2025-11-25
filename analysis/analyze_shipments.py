#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Shipments 데이터 분석 스크립트
"""

import pandas as pd
import numpy as np
from datetime import datetime

# 데이터 로드
df = pd.read_csv('data/shipments.csv', encoding='utf-8-sig')
df['배송시작일시'] = pd.to_datetime(df['배송시작일시'])
df['배송완료일시'] = pd.to_datetime(df['배송완료일시'], errors='coerce')

print("="*60)
print("Shipments 데이터 분석 결과")
print("="*60)

# 기본 정보
print(f"\n전체 행 수: {len(df):,}행")
print(f"컬럼 수: {len(df.columns)}개")

# 1. 배송 상태 분석
print("\n" + "-"*60)
print("1. 배송 상태 분석")
print("-"*60)
status_counts = df['배송상태'].value_counts()
for status, count in status_counts.items():
    pct = (count / len(df)) * 100
    print(f"  {status}: {count:,}건 ({pct:.1f}%)")

# 2. 배송 시간 분석
print("\n" + "-"*60)
print("2. 배송 시간 분석")
print("-"*60)
# 완료된 배송만 분석
completed = df[df['배송상태'] == '완료'].copy()
if len(completed) > 0:
    completed['배송소요시간'] = (completed['배송완료일시'] - completed['배송시작일시']).dt.total_seconds() / 3600 / 24
    print(f"완료된 배송 건수: {len(completed):,}건")
    print(f"평균 배송 소요 시간: {completed['배송소요시간'].mean():.1f}일")
    print(f"최소 배송 시간: {completed['배송소요시간'].min():.1f}일")
    print(f"최대 배송 시간: {completed['배송소요시간'].max():.1f}일")

# 3. 배송 거리 분석
print("\n" + "-"*60)
print("3. 배송 거리 분석")
print("-"*60)
print(f"평균 배송 거리: {df['배송거리'].mean():.1f}km")
print(f"최소 거리: {df['배송거리'].min()}km")
print(f"최대 거리: {df['배송거리'].max()}km")

# 거리 구간별 분포
distance_ranges = {
    '근거리 (50km 이하)': (df['배송거리'] <= 50).sum(),
    '중거리 (51~200km)': ((df['배송거리'] > 50) & (df['배송거리'] <= 200)).sum(),
    '장거리 (201~350km)': ((df['배송거리'] > 200) & (df['배송거리'] <= 350)).sum(),
    '초장거리 (351km 이상)': (df['배송거리'] > 350).sum()
}
print("\n거리 구간별 분포:")
for range_name, count in distance_ranges.items():
    pct = (count / len(df)) * 100
    print(f"  {range_name}: {count:,}건 ({pct:.1f}%)")

# 4. 배송 비용 분석
print("\n" + "-"*60)
print("4. 배송 비용 분석")
print("-"*60)
print(f"평균 배송 비용: {df['배송비용'].mean():,.0f}원")
print(f"최소 배송 비용: {df['배송비용'].min():,}원")
print(f"최대 배송 비용: {df['배송비용'].max():,}원")

# 거리별 평균 배송 비용
print("\n거리 구간별 평균 배송 비용:")
for range_name in distance_ranges.keys():
    if '50km 이하' in range_name:
        subset = df[df['배송거리'] <= 50]
    elif '51~200km' in range_name:
        subset = df[(df['배송거리'] > 50) & (df['배송거리'] <= 200)]
    elif '201~350km' in range_name:
        subset = df[(df['배송거리'] > 200) & (df['배송거리'] <= 350)]
    else:
        subset = df[df['배송거리'] > 350]
    if len(subset) > 0:
        print(f"  {range_name}: {subset['배송비용'].mean():,.0f}원")

# 5. 운송사별 성과 분석
print("\n" + "-"*60)
print("5. 운송사별 성과 분석")
print("-"*60)
print(f"전체 운송사 수: {df['운송사ID'].nunique()}개")
carrier_counts = df['운송사ID'].value_counts()
print(f"운송사당 평균 배송 건수: {carrier_counts.mean():.1f}건")
print("\n운송사별 배송 건수:")
for carrier, count in carrier_counts.items():
    pct = (count / len(df)) * 100
    print(f"  {carrier}: {count:,}건 ({pct:.1f}%)")

# 운송사별 배송 상태
print("\n운송사별 배송 완료율:")
for carrier in carrier_counts.index[:5]:  # 상위 5개만
    carrier_df = df[df['운송사ID'] == carrier]
    if len(carrier_df) > 0:
        completion_rate = (carrier_df['배송상태'] == '완료').sum() / len(carrier_df) * 100
        print(f"  {carrier}: {completion_rate:.1f}%")

print("\n" + "="*60)
print("분석 완료!")
print("="*60)


