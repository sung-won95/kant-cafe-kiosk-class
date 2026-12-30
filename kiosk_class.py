# 카페 키오스크 3 - 클래스로 묶기
# 이 코드는 이미 잘 돌아갑니다. TODO 1번부터 하나씩 클래스로 만들어 보세요.
# 하나 바꿀 때마다 실행해서 결과가 전과 똑같은지 확인하세요.

# ===== 클래스 만드는 곳 =====
# 아래 함수들을 보고 클래스로 옮겨 보세요. 자세한 설명은 README.md에 있습니다.

# TODO 1. Menu : 메뉴 하나 (번호, 이름, 가격)

# TODO 2. OrderItem : 주문 한 줄 (메뉴, 수량)

# TODO 3. Cart : 장바구니 (주문 목록)

# TODO 4. Kiosk : 키오스크 (메뉴 목록, 장바구니) - 메뉴판 출력, 메뉴 찾기

# TODO 5. Kiosk에 영수증 출력과 주문 받기(run)를 추가한다


# ===== 지난번에 만든 함수 =====
# 클래스로 옮긴 함수는 여기서 지웁니다. TODO 5까지 끝나면 모두 없어집니다.
def print_menu(menus):
    for menu in menus:
        print(f"{menu['id']}. {menu['name']} - {menu['price']}원")


def find_menu(menus, menu_id):
    for menu in menus:
        if menu["id"] == menu_id:
            return menu
    return None


def add_to_cart(cart, menu, count):
    cart.append({"name": menu["name"], "price": menu["price"], "count": count})


def calc_total(cart):
    total = 0
    for item in cart:
        total += item["price"] * item["count"]
    return total


def print_receipt(cart):
    print("=== 영수증 ===")
    for item in cart:
        amount = item["price"] * item["count"]
        print(f"{item['name']} x {item['count']} = {amount}원")

    total = calc_total(cart)

    print(f"합계: {total}원")
    if total >= 10000:
        discount = total * 10 // 100
        total -= discount
        print(f"할인: -{discount}원")
    print(f"결제 금액: {total}원")


# ===== 키오스크 시작 =====
menus = [
    {"id": 1, "name": "아메리카노", "price": 3000},
    {"id": 2, "name": "라떼", "price": 4500},
    {"id": 3, "name": "쿠키", "price": 2500},
    {"id": 4, "name": "케이크", "price": 6500},
]

cart = []

print("=== 카페 키오스크 ===")
print_menu(menus)
print("0. 결제하기")

while True:
    choice = int(input("메뉴 번호: "))
    if choice == 0:
        break

    selected = find_menu(menus, choice)
    if selected is None:
        print("없는 메뉴입니다. 다시 선택해주세요.")
        continue

    count = int(input("수량: "))
    if count < 1:
        print("수량은 1개 이상이어야 합니다.")
        continue

    add_to_cart(cart, selected, count)

if len(cart) == 0:
    print("주문 내역이 없습니다.")
else:
    print_receipt(cart)
