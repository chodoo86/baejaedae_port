#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
통합 분석 스크립트
주문-배송-재고 데이터를 통합 분석합니다.
"""

import pandas as pd
import numpy as np
from datetime import datetime

# 데이터 로드
orders_df = pd.read_csv('data/orders.csv', encoding='utf-8-sig')
shipments_df = pd.read_csv('data/shipments.csv', encoding='utf-8-sig')
inventory_df = pd.read_csv('data/warehouse_inventory.csv', encoding='utf-8-sig')

# 날짜 변환
orders_df['주문일시'] = pd.to_datetime(orders_df['주문일시'])
shipments_df['배송시작일시'] = pd.to_datetime(shipments_df['배송시작일시'])
shipments_df['배송완료일시'] = pd.to_datetime(shipments_df['배송완료일시'], errors='coerce')

print("="*60)
print("통합 분석 결과")
print("="*60)

# 데이터셋 통합 정보
print(f"\n데이터셋 정보:")
print(f"  주문 데이터: {len(orders_df):,}건")
print(f"  배송 데이터: {len(shipments_df):,}건")
print(f"  창고 재고 데이터: {len(inventory_df):,}건")

# 1. 주문-배송 연계 분석
print("\n" + "-"*60)
print("1. 주문-배송 연계 분석")
print("-"*60)
order_with_shipment = orders_df[orders_df['주문ID'].isin(shipments_df['주문ID'])].copy()
order_without_shipment = orders_df[~orders_df['주문ID'].isin(shipments_df['주문ID'])].copy()

print(f"배송이 생성된 주문: {len(order_with_shipment):,}건 ({len(order_with_shipment)/len(orders_df)*100:.1f}%)")
print(f"배송이 없는 주문: {len(order_without_shipment):,}건 ({len(order_without_shipment)/len(orders_df)*100:.1f}%)")

# 주문-배송 시간 분석
merged = shipments_df.merge(orders_df, on='주문ID', how='left')
completed = merged[merged['배송상태'] == '완료'].copy()
if len(completed) > 0:
    completed['주문_배송시작'] = (completed['배송시작일시'] - completed['주문일시']).dt.total_seconds() / 3600 / 24
    completed['배송_소요시간'] = (completed['배송완료일시'] - completed['배송시작일시']).dt.total_seconds() / 3600 / 24
    completed['전체_소요시간'] = (completed['배송완료일시'] - completed['주문일시']).dt.total_seconds() / 3600 / 24
    
    print(f"\n완료된 배송 시간 분석:")
    print(f"  주문 ~ 배송 시작: 평균 {completed['주문_배송시작'].mean():.1f}일")
    print(f"  배송 시작 ~ 완료: 평균 {completed['배송_소요시간'].mean():.1f}일")
    print(f"  전체 소요 시간: 평균 {completed['전체_소요시간'].mean():.1f}일")

# 2. 주문-재고 연계 분석
print("\n" + "-"*60)
print("2. 주문-재고 연계 분석")
print("-"*60)
ordered_products = orders_df['상품ID'].unique()
inventory_products = inventory_df['상품ID'].unique()
available_products = set(ordered_products) & set(inventory_products)
unavailable_products = set(ordered_products) - set(inventory_products)

print(f"주문된 상품 수: {len(ordered_products)}개")
print(f"재고 보유 상품 수: {len(inventory_products)}개")
print(f"재고 보유율: {len(available_products)/len(ordered_products)*100:.1f}%")
print(f"품절 상품: {len(unavailable_products)}개 ({len(unavailable_products)/len(ordered_products)*100:.1f}%)")

# 지역별 재고-수요 매칭
print("\n지역별 재고-수요 매칭:")
region_inventory = inventory_df.groupby('창고위치')['상품ID'].nunique().to_dict()
region_orders = orders_df.groupby('배송지역')['상품ID'].nunique().to_dict()

for region in ['서울', '경기', '부산', '대구', '광주']:
    inventory_count = region_inventory.get(region, 0)
    order_count = region_orders.get(region, 0)
    if inventory_count > 0 and order_count > 0:
        match_rate = min(inventory_count / order_count * 100, 100)
        print(f"  {region}: 재고 {inventory_count}개 상품, 주문 {order_count}개 상품 (매칭률: {match_rate:.1f}%)")

# 3. 지역별 물류 효율성
print("\n" + "-"*60)
print("3. 지역별 물류 효율성")
print("-"*60)
region_metrics = {}
for region in orders_df['배송지역'].unique():
    region_orders = orders_df[orders_df['배송지역'] == region]
    region_shipments = merged[merged['배송지역'] == region]
    
    order_count = len(region_orders)
    avg_amount = region_orders['주문금액'].mean()
    
    if len(region_shipments) > 0:
        completed_shipments = region_shipments[region_shipments['배송상태'] == '완료']
        if len(completed_shipments) > 0:
            avg_delivery_time = completed_shipments['전체_소요시간'].mean()
            avg_cost = region_shipments['배송비용'].mean()
            avg_distance = region_shipments['배송거리'].mean()
            completion_rate = len(completed_shipments) / len(region_shipments) * 100
            
            region_metrics[region] = {
                'order_count': order_count,
                'avg_amount': avg_amount,
                'avg_delivery_time': avg_delivery_time,
                'avg_cost': avg_cost,
                'avg_distance': avg_distance,
                'completion_rate': completion_rate
            }

# 상위 지역 정렬
top_regions = sorted(region_metrics.items(), key=lambda x: x[1]['order_count'], reverse=True)[:5]
print("\n지역별 주요 지표 (주문 건수 상위 5개):")
for region, metrics in top_regions:
    print(f"\n  {region}:")
    print(f"    주문 건수: {metrics['order_count']:,}건")
    print(f"    평균 주문 금액: {metrics['avg_amount']:,.0f}원")
    print(f"    평균 배송 시간: {metrics['avg_delivery_time']:.1f}일")
    print(f"    평균 배송 비용: {metrics['avg_cost']:,.0f}원")
    print(f"    평균 배송 거리: {metrics['avg_distance']:.1f}km")
    print(f"    배송 완료율: {metrics['completion_rate']:.1f}%")

# 4. KPI 통합 지표
print("\n" + "-"*60)
print("4. 핵심 성과 지표 (KPI)")
print("-"*60)

# 배송 완료율
total_completed = (shipments_df['배송상태'] == '완료').sum()
completion_rate = total_completed / len(shipments_df) * 100
print(f"배송 완료율: {completion_rate:.1f}% (목표: 95%)")

# 평균 배송 시간
if len(completed) > 0:
    avg_delivery_time = completed['전체_소요시간'].mean()
    print(f"평균 배송 시간: {avg_delivery_time:.1f}일 (목표: 3일)")

# 지연율
delay_rate = (shipments_df['배송상태'] == '지연').sum() / len(shipments_df) * 100
print(f"지연율: {delay_rate:.1f}% (목표: 3%)")

# 품절률
stockout_rate = len(unavailable_products) / len(ordered_products) * 100
print(f"품절률: {stockout_rate:.1f}% (목표: 2%)")

# 평균 배송 비용
avg_shipping_cost = shipments_df['배송비용'].mean()
print(f"평균 배송 비용: {avg_shipping_cost:,.0f}원 (목표: 15,000원)")

# 평균 보관 비용
avg_storage_cost = inventory_df['보관비용'].mean()
print(f"평균 보관 비용: {avg_storage_cost:,.0f}원 (목표: 100,000원)")

print("\n" + "="*60)
print("통합 분석 완료!")
print("="*60)


