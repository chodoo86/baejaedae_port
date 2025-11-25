# -*- coding: utf-8 -*-
"""
Created on Tue Nov 25 23:31:29 2025

@author: wheng
"""

import pandas as pd
import numpy as np

dr_orders = pd.read_csv(r"C:\Users\wheng\proj\301_배재대_포트폴리오특강\data\orders.csv", encoding="utf-8-sig")
shipments_df = pd.read_csv(r"C:\Users\wheng\proj\301_배재대_포트폴리오특강\data\shipments.csv", encoding="utf-8-sig")

dr_orders.info()


# 6. 고객 분석
print(f"전체 고객 수: {dr_orders['고객ID'].nunique():,}명")
customer_order_counts = dr_orders['고객ID'].value_counts()
print(f"고객당 평균 주문 횟수: {customer_order_counts.mean():.1f}회")



# 고객ID별 주문금액 합계
customer_total = dr_orders.groupby('고객ID')['주문금액'].sum().reset_index()
customer_total.columns = ['고객ID', '총주문금액']

# 정렬 (총주문금액 내림차순)
customer_total = customer_total.sort_values('총주문금액', ascending=False)

# 결과 출력
print("="*60)
print("고객ID별 총 주문금액")
print("="*60)
print(f"\n총 고객 수: {len(customer_total):,}명")
print(f"전체 주문 금액 합계: {customer_total['총주문금액'].sum():,.0f}원")
print(f"고객당 평균 주문 금액: {customer_total['총주문금액'].mean():,.0f}원")
print(f"\n최고 주문 고객: {customer_total['총주문금액'].max():,.0f}원")


# 상위 10명 출력
print("\n" + "-"*60)
print("상위 10명 고객")
print("-"*60)
for idx, row in customer_total.head(10).iterrows():
    print(f"{row['고객ID']}: {row['총주문금액']:,.0f}원")
    

'====================================================='



# 2. 날짜 형식 변환
dr_orders['주문일시'] = pd.to_datetime(dr_orders['주문일시'])
shipments_df['배송시작일시'] = pd.to_datetime(shipments_df['배송시작일시'])
shipments_df['배송완료일시'] = pd.to_datetime(shipments_df['배송완료일시'], errors='coerce')
    
# 3-1. 배송소요시간(일) - 배송 시작부터 완료까지
shipments_df['배송소요시간(일)'] = (shipments_df['배송완료일시'] - shipments_df['배송시작일시']).dt.total_seconds() / (3600 * 24)

merged_df = shipments_df.merge(
    dr_orders,
    on='주문ID',
    how='left',  # 배송 데이터 기준 (배송이 없는 주문 제외)
    suffixes=('', '_주문')
)


# 5-1. 전체소요시간(일) - 주문일시부터 배송완료일시까지
merged_df['전체소요시간(일)'] = (merged_df['배송완료일시'] - merged_df['주문일시']).dt.total_seconds() / (3600 * 24)
    
    
merged_df.to_csv(r"C:\Users\wheng\proj\301_배재대_포트폴리오특강\data\merge.csv", encoding="utf-8-sig")
    
    
    
    
    
    
    