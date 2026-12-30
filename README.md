# 카페 키오스크 3 - 클래스로 묶기

지난번에 함수로 묶은 키오스크를 **클래스로 옮기는** 실습입니다. 새로운 기능은 만들지 않습니다.

`kiosk_class.py`는 처음부터 잘 돌아갑니다. 클래스로 바꾼 뒤에도 **결과가 똑같으면 성공**입니다.

## 목표

따로 있던 데이터(`menus`, `cart`)와 함수를 관련 있는 것끼리 묶으세요. 다 끝나면 "키오스크 시작" 부분에는 아래처럼 메뉴 목록과 두 줄만 남습니다.

```python
kiosk = Kiosk(menus)
kiosk.run()
```

## 클래스 먼저 보기

클래스는 데이터와 함수를 하나로 묶는 틀입니다. 키오스크와 상관없는 예시로 모양을 익혀 보세요.

```python
class Student:
    def __init__(self, name, score):  # 객체를 만들 때 자동으로 실행된다
        self.name = name              # 이 객체의 데이터(속성)로 저장한다
        self.score = score

    def is_pass(self):                # 객체가 하는 일(메서드)
        return self.score >= 60


minsu = Student("민수", 80)   # 객체 만들기
print(minsu.name)             # 민수
print(minsu.is_pass())        # True
```

- `self`는 **지금 이 객체 자신**입니다. 메서드를 부를 때는 `self` 자리에 값을 넣지 않습니다.
- 딕셔너리는 `student["name"]`, 객체는 `student.name`으로 꺼냅니다.

## 시작하기

1. 이 저장소를 **Fork**합니다.
2. Fork한 **자기 저장소**를 clone합니다.
   ```
   git clone https://github.com/<내 아이디>/kant-cafe-kiosk-class.git
   ```
3. VS Code로 폴더를 열고 브랜치를 만듭니다. **브랜치 하나**에서 모든 문제를 풉니다.
   ```
   git switch -c class
   ```

## 푸는 순서

1. 위쪽 "클래스 만드는 곳"에 클래스를 만듭니다.
2. 원래 코드가 클래스를 쓰도록 고칩니다.
3. 클래스로 옮긴 함수는 지웁니다.
4. 실행해서 결과가 전과 같은지 확인합니다.
   ```
   python kiosk_class.py
   ```

## 문제

| TODO | 클래스 | 속성 (데이터) | 메서드 (하는 일) |
| --- | --- | --- | --- |
| 1 | `Menu` | `id`, `name`, `price` | `show` |
| 2 | `OrderItem` | `menu`, `count` | `calc_amount` |
| 3 | `Cart` | `items` | `add`, `calc_total`, `is_empty` |
| 4 | `Kiosk` | `menus`, `cart` | `print_menu`, `find_menu` |
| 5 | `Kiosk` | | `print_receipt`, `run` |

### TODO 1. `Menu` - 메뉴 하나

- `show`는 `1. 아메리카노 - 3000원`처럼 메뉴 한 줄을 출력합니다.
- `menus`의 딕셔너리 4개를 `Menu` 객체로 바꾸세요.
- `menu["name"]`처럼 메뉴를 딕셔너리로 쓰던 곳을 모두 `menu.name`으로 고치세요.

### TODO 2. `OrderItem` - 주문 한 줄

- 이름과 가격을 따로 저장하지 말고 `Menu` 객체를 통째로 `menu`에 저장합니다.
- `calc_amount`는 가격 x 수량을 돌려줍니다.
- `add_to_cart`가 딕셔너리 대신 `OrderItem` 객체를 담도록 고치세요. `calc_total`과 `print_receipt`도 함께 고칩니다.
- 힌트: 주문한 메뉴의 이름은 `item.menu.name`입니다.

### TODO 3. `Cart` - 장바구니

- `items`는 빈 리스트로 시작합니다. `Cart()`처럼 값을 넣지 않고 만듭니다.
- `add`는 메뉴와 수량을 받아 담고, `calc_total`은 합계를 돌려주고, `is_empty`는 비어 있으면 `True`를 돌려줍니다.
- `add_to_cart`, `calc_total` 함수는 지웁니다.

### TODO 4. `Kiosk` - 메뉴판과 메뉴 찾기

- 메뉴 목록을 받아 `menus`에 저장하고, `cart`에는 새 `Cart` 객체를 만들어 저장합니다.
- `print_menu`, `find_menu` 함수를 메서드로 옮깁니다. `menus`는 이제 매개변수로 받지 않아도 됩니다. 왜 그럴까요?

### TODO 5. `Kiosk` - 영수증과 주문 받기

- `print_receipt` 함수를 메서드로 옮깁니다.
- 제목 출력부터 `while`문, 영수증 출력까지를 `run` 메서드로 옮깁니다.
- 힌트: 같은 객체의 메서드는 `self.print_menu()`처럼 부릅니다.

`global`은 사용하지 않습니다.

## 확인용 실행 예시

아래처럼 입력했을 때 결과가 같아야 합니다.

```
=== 카페 키오스크 ===
1. 아메리카노 - 3000원
2. 라떼 - 4500원
3. 쿠키 - 2500원
4. 케이크 - 6500원
0. 결제하기
메뉴 번호: 1
수량: 2
메뉴 번호: 9
없는 메뉴입니다. 다시 선택해주세요.
메뉴 번호: 2
수량: 1
메뉴 번호: 0
=== 영수증 ===
아메리카노 x 2 = 6000원
라떼 x 1 = 4500원
합계: 10500원
할인: -1050원
결제 금액: 9450원
```

바로 0번을 누르면 `주문 내역이 없습니다.`가 나와야 합니다.

## 자주 나는 오류

| 오류 | 확인할 것 |
| --- | --- |
| `'Menu' object is not subscriptable` | 객체를 `menu["name"]`으로 꺼내고 있지 않은지 |
| `takes 0 positional arguments but 1 was given` | 메서드의 첫 번째 매개변수에 `self`가 있는지 |
| `name 'cart' is not defined` | 메서드 안에서 `self.cart`로 썼는지 |

## 제출 방법

문제를 하나 풀 때마다 커밋하고 올립니다. 아래는 1번 문제의 예시입니다.

```
git add kiosk_class.py
git commit -m "TODO 1 Menu 클래스"
git push -u origin class
```

TODO 5까지 push한 뒤 **자기 저장소 링크**를 제출합니다. Pull Request는 보내지 않아도 됩니다.

## 도전 과제 (선택)

1. `Kiosk` 객체를 2개 만들어 차례로 `run`을 실행하세요. 첫 번째 손님의 주문이 두 번째 영수증에 섞이지 않는 이유를 설명해 보세요.
2. `Menu`를 **상속**받아 할인 메뉴 `SaleMenu`를 만드세요. `SaleMenu(5, "마카롱", 3000, 20)`은 20% 할인된 2400원에 팔리고, 메뉴판에는 `5. 마카롱 - 2400원 (20% 할인)`으로 나옵니다. `Cart`와 `Kiosk`는 고치지 않습니다.
