#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""CSV 파일 직접 생성 스크립트"""
import csv
import random
from datetime import datetime, timedelta

# 시드 고정
random.seed(42)

# 기간 설정
start_date = datetime(2023, 1, 1)
end_date = datetime(2024, 1, 1)
total_days = (end_date - start_date).days

# 데이터 설정
regions = ['서울', '경기', '인천', '부산', '대구', '광주', '대전', '울산',
           '강원', '충북', '충남', '전북', '전남', '경북', '경남', '제주']
priorities = ['일반', '긴급', '프리미엄']
region_distances = {
    '서울': (5, 30), '경기': (20, 50), '인천': (30, 60),
    '부산': (400, 450), '대구': (300, 350), '광주': (250, 300),
    '대전': (150, 200), '울산': (350, 400), '강원': (100, 200),
    '충북': (100, 150), '충남': (120, 180), '전북': (200, 250),
    '전남': (250, 320), '경북': (250, 300), '경남': (300, 350), '제주': (450, 500)
}

warehouses = ['창고-A', '창고-B', '창고-C', '창고-D', '창고-E']
warehouse_locations = {
    '창고-A': '서울', '창고-B': '경기', '창고-C': '부산',
    '창고-D': '대구', '창고-E': '광주'
}

# 메인 실행 블록
def main():
    print("="*60)
    print("물류 데이터 CSV 파일 생성 시작")
    print("="*60)
    
    # 1. orders.csv 생성
    print("\n[1/3] orders.csv 생성 중...")
    num_orders = random.randint(3000, 4001)
    orders = []
    
    for i in range(num_orders):
        order_date = start_date + timedelta(
            days=random.randint(0, total_days),
            hours=random.randint(0, 23),
            minutes=random.randint(0, 59)
        )
        orders.append({
            '주문ID': f'ORD{i+1:06d}',
            '고객ID': f'CUST{random.randint(1, 501):05d}',
            '주문일시': order_date.strftime('%Y-%m-%d %H:%M:%S'),
            '상품ID': f'PROD{random.randint(1, 201):04d}',
            '수량': random.randint(1, 21),
            '주문금액': random.randint(10000, 500001),
            '배송지역': random.choice(regions),
            '우선순위': random.choices(priorities, weights=[70, 20, 10])[0]
        })
    
    orders.sort(key=lambda x: x['주문일시'])
    
    with open('orders.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=orders[0].keys())
        writer.writeheader()
        writer.writerows(orders)
    print(f"  ✓ orders.csv 생성 완료: {len(orders):,}행, {len(orders[0].keys())}컬럼")
    
    # orders 데이터를 딕셔너리로 변환
    orders_dict = {o['주문ID']: o for o in orders}
    
    # 2. shipments.csv 생성
    print("\n[2/3] shipments.csv 생성 중...")
    num_shipments = random.randint(3000, 4001)
    shipments = []
    
    for i in range(num_shipments):
        order_id = random.choice(list(orders_dict.keys()))
        order_info = orders_dict[order_id]
        order_date = datetime.strptime(order_info['주문일시'], '%Y-%m-%d %H:%M:%S')
        
        delay_hours = random.randint(1, 73)
        start_date_obj = order_date + timedelta(hours=delay_hours)
        
        if random.random() < 0.9:
            duration_hours = random.randint(6, 121)
            end_date_obj = start_date_obj + timedelta(hours=duration_hours)
            status = '완료'
            end_date_str = end_date_obj.strftime('%Y-%m-%d %H:%M:%S')
        else:
            if random.random() < 0.5:
                status = '진행중'
                end_date_str = ''
            else:
                duration_hours = random.randint(6, 121)
                end_date_obj = start_date_obj + timedelta(hours=duration_hours)
                status = '지연'
                end_date_str = end_date_obj.strftime('%Y-%m-%d %H:%M:%S')
        
        region = order_info['배송지역']
        min_dist, max_dist = region_distances.get(region, (50, 100))
        distance = random.randint(min_dist, max_dist + 1)
        shipping_cost = int(order_info['주문금액'] * random.uniform(0.03, 0.10))
        
        shipments.append({
            '배송ID': f'SHP{i+1:06d}',
            '주문ID': order_id,
            '배송시작일시': start_date_obj.strftime('%Y-%m-%d %H:%M:%S'),
            '배송완료일시': end_date_str,
            '배송상태': status,
            '운송사ID': f'TRANS{random.randint(1, 11):02d}',
            '배송비용': shipping_cost,
            '배송거리': distance
        })
    
    with open('shipments.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=shipments[0].keys())
        writer.writeheader()
        writer.writerows(shipments)
    print(f"  ✓ shipments.csv 생성 완료: {len(shipments):,}행, {len(shipments[0].keys())}컬럼")
    
    # 3. warehouse_inventory.csv 생성
    print("\n[3/3] warehouse_inventory.csv 생성 중...")
    num_records = random.randint(2000, 3001)
    inventory = []
    
    products = [f'PROD{i:04d}' for i in range(1, 201)]
    combos = []
    for _ in range(num_records):
        combos.append((random.choice(products), random.choice(warehouses)))
    
    unique_combos = list(set(combos))
    while len(unique_combos) < num_records:
        unique_combos.append((random.choice(products), random.choice(warehouses)))
    
    for combo in unique_combos[:num_records]:
        product_id, warehouse_id = combo
        quantity = random.randint(0, 1001)
        
        inbound_date = start_date + timedelta(
            days=random.randint(0, total_days),
            hours=random.randint(0, 23)
        )
        
        if quantity > 0 and random.random() < 0.7:
            # 출고일시 계산: 입고일 이후 ~ 종료일 이전
            days_remaining = (end_date - inbound_date).days
            if days_remaining > 0:
                outbound_days = random.randint(1, days_remaining)
                outbound_date = inbound_date + timedelta(days=outbound_days)
                outbound_str = outbound_date.strftime('%Y-%m-%d %H:%M:%S')
            else:
                # 입고일이 종료일에 가까워서 출고일을 설정할 수 없는 경우
                outbound_str = ''
        else:
            outbound_str = ''
        
        inventory.append({
            '창고ID': warehouse_id,
            '상품ID': product_id,
            '재고수량': quantity,
            '입고일시': inbound_date.strftime('%Y-%m-%d %H:%M:%S'),
            '최종출고일시': outbound_str,
            '보관비용': int(quantity * random.uniform(100, 500)),
            '창고위치': warehouse_locations[warehouse_id]
        })
    
    with open('warehouse_inventory.csv', 'w', newline='', encoding='utf-8-sig') as f:
        writer = csv.DictWriter(f, fieldnames=inventory[0].keys())
        writer.writeheader()
        writer.writerows(inventory)
    print(f"  ✓ warehouse_inventory.csv 생성 완료: {len(inventory):,}행, {len(inventory[0].keys())}컬럼")
    
    print("\n" + "="*60)
    print("모든 CSV 파일 생성 완료!")
    print("="*60)
    print(f"\n생성된 파일:")
    print(f"  - orders.csv ({len(orders):,}행)")
    print(f"  - shipments.csv ({len(shipments):,}행)")
    print(f"  - warehouse_inventory.csv ({len(inventory):,}행)")

if __name__ == '__main__':
    main()

