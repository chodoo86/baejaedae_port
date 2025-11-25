#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
HTML 파일을 업데이트하여 Python 코드와 실제 계산 결과를 포함
"""

import pandas as pd
import numpy as np
from datetime import datetime

# 데이터 분석 함수들
def get_orders_analysis():
    df = pd.read_csv('data/orders.csv', encoding='utf-8-sig')
    df['주문일시'] = pd.to_datetime(df['주문일시'])
    
    # 금액 구간별 분포
    amount_ranges = {
        '10만원 미만': (df['주문금액'] < 100000).sum(),
        '10만원 ~ 25만원': ((df['주문금액'] >= 100000) & (df['주문금액'] < 250000)).sum(),
        '25만원 ~ 40만원': ((df['주문금액'] >= 250000) & (df['주문금액'] < 400000)).sum(),
        '40만원 이상': (df['주문금액'] >= 400000).sum()
    }
    
    # 시간대 분석
    df['시간'] = df['주문일시'].dt.hour
    df['시간대'] = pd.cut(df['시간'], bins=[0, 12, 18, 24], 
                     labels=['오전 (00:00~12:00)', '오후 (12:00~18:00)', '저녁/밤 (18:00~24:00)'])
    time_counts = df['시간대'].value_counts()
    
    return {
        'total_rows': len(df),
        'period': f"{df['주문일시'].min().strftime('%Y-%m-%d')} ~ {df['주문일시'].max().strftime('%Y-%m-%d')}",
        'avg_amount': df['주문금액'].mean(),
        'median_amount': df['주문금액'].median(),
        'avg_quantity': df['수량'].mean(),
        'amount_ranges': amount_ranges,
        'region_counts': df['배송지역'].value_counts().head(10).to_dict(),
        'priority_counts': df['우선순위'].value_counts().to_dict(),
        'time_distribution': time_counts.to_dict(),
        'customer_count': df['고객ID'].nunique(),
        'customer_avg_orders': df['고객ID'].value_counts().mean(),
        'product_count': df['상품ID'].nunique(),
        'monthly_counts': df['주문일시'].dt.month.value_counts().sort_index().to_dict()
    }

def get_shipments_analysis():
    df = pd.read_csv('data/shipments.csv', encoding='utf-8-sig')
    df['배송시작일시'] = pd.to_datetime(df['배송시작일시'])
    df['배송완료일시'] = pd.to_datetime(df['배송완료일시'], errors='coerce')
    
    completed = df[df['배송상태'] == '완료'].copy()
    avg_delivery_time = None
    if len(completed) > 0:
        completed['배송소요시간'] = (completed['배송완료일시'] - completed['배송시작일시']).dt.total_seconds() / 3600 / 24
        avg_delivery_time = completed['배송소요시간'].mean()
    
    return {
        'total_rows': len(df),
        'status_counts': df['배송상태'].value_counts().to_dict(),
        'avg_cost': df['배송비용'].mean(),
        'avg_distance': df['배송거리'].mean(),
        'avg_delivery_time': avg_delivery_time,
        'distance_ranges': {
            '50km 이하': (df['배송거리'] <= 50).sum(),
            '51~200km': ((df['배송거리'] > 50) & (df['배송거리'] <= 200)).sum(),
            '201~350km': ((df['배송거리'] > 200) & (df['배송거리'] <= 350)).sum(),
            '351km 이상': (df['배송거리'] > 350).sum()
        },
        'carrier_count': df['운송사ID'].nunique(),
        'carrier_counts': df['운송사ID'].value_counts().head(5).to_dict()
    }

def get_inventory_analysis():
    df = pd.read_csv('data/warehouse_inventory.csv', encoding='utf-8-sig')
    df['입고일시'] = pd.to_datetime(df['입고일시'])
    df['최종출고일시'] = pd.to_datetime(df['최종출고일시'], errors='coerce')
    
    return {
        'total_rows': len(df),
        'warehouse_counts': df['창고ID'].value_counts().to_dict(),
        'avg_quantity': df['재고수량'].mean(),
        'avg_cost': df['보관비용'].mean(),
        'quantity_ranges': {
            '0개 (품절)': (df['재고수량'] == 0).sum(),
            '1~200개': ((df['재고수량'] > 0) & (df['재고수량'] <= 200)).sum(),
            '201~500개': ((df['재고수량'] > 200) & (df['재고수량'] <= 500)).sum(),
            '501~800개': ((df['재고수량'] > 500) & (df['재고수량'] <= 800)).sum(),
            '801개 이상': (df['재고수량'] > 800).sum()
        },
        'has_outbound': df['최종출고일시'].notna().sum(),
        'product_count': df['상품ID'].nunique()
    }

# 결과 계산
orders_stats = get_orders_analysis()
shipments_stats = get_shipments_analysis()
inventory_stats = get_inventory_analysis()

print("분석 완료!")


