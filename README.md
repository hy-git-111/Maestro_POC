# Maestro Android Hybrid POC

G마켓 Android APK를 Emulator에 설치하고, Maestro Flow로 주요 사용자 흐름을 검증하는 POC입니다.

Python/pytest는 Emulator 실행, APK 설치, Maestro CLI 실행을 담당합니다. 실제 화면 조작은 Maestro YAML Flow가 담당합니다.

## 현재 범위

- 앱 실행 sanity 확인
- 상품 주문 시나리오 초안: 홈 > 로그인 > 검색 > 상품 상세 > 주문서 진입

## 폴더 구조

```text
apk/
  gmarket_10.8.5.apk

maestro/
  pages/                 # 화면별 selector/text 정의
  common/                # 재사용 subflow
  flows/
    sanity/              # 앱 진입 확인
    scenario/            # 업무 시나리오

qa/
  flows/                 # 실행할 Maestro flow 메타데이터
  runner/                # Emulator, APK install, Maestro CLI 실행

tests/                   # pytest 진입점
```

## 주요 파일

- `maestro/flows/sanity/gmarket_launch.yaml`: 앱 실행 sanity flow
- `maestro/flows/scenario/order_product.yaml`: 상품 주문 시나리오
- `maestro/common/login.yaml`: 로그인 subflow
- `maestro/common/search_product.yaml`: 상품 검색 subflow
- `maestro/common/order_product.yaml`: 상품 선택, 옵션 선택, 주문서 진입 subflow
- `maestro/common/close_permissions.yaml`: Android 권한 팝업 처리
- `maestro/common/close_popups.yaml`: 앱 내부 랜덤 팝업 처리
- `maestro/pages/*.js`: Maestro YAML에서 참조하는 화면 요소값
- `qa/flows/flow_definition.py`: pytest에서 실행할 Flow Object 목록

## 환경 준비

필요 항목:

- Python 3.11 이상
- Java 17 이상
- Android SDK, Platform Tools, Emulator, System Image
- Maestro CLI
- pytest

Python 의존성 설치:

```powershell
python -m pip install -e ".[test]"
```

환경 확인:

```powershell
python --version
java -version
adb version
maestro --help
```

## 실행

Sanity:

```powershell
python -m pytest tests/test_sanity.py
```

상품 주문 시나리오는 로그인 계정값이 필요합니다. 계정 정보는 파일에 저장하지 말고 실행 환경변수로 넘깁니다.

```powershell
$env:GMARKET_ID="아이디"
$env:GMARKET_PASSWORD="비밀번호"
python -m pytest tests/test_payment_scenario.py
```

기본 실행 환경값:

```text
AVD_NAME=AOS16_CLI
DEVICE_ID=emulator-5554
AVD_FOREGROUND=true
AVD_BOOT_TIMEOUT_SEC=180
```

필요하면 PowerShell에서 변경합니다.

```powershell
$env:AVD_NAME="AOS16_CLI"
$env:DEVICE_ID="emulator-5554"
$env:AVD_BOOT_TIMEOUT_SEC="300"
```

## Maestro Studio

화면에서 Maestro가 실제로 인식하는 text/id를 확인할 때 사용합니다.

```powershell
maestro studio
```

Studio에서 확인한 값은 `maestro/pages/*.js`에 반영합니다. 예를 들어 검색 결과 상품명 id가 바뀌면 `maestro/pages/srp.js`를 수정합니다.

## 계정 정보 보안

계정 정보는 저장소 파일에 만들지 않습니다.

권장 방식:

```powershell
$env:GMARKET_ID="아이디"
$env:GMARKET_PASSWORD="비밀번호"
```

Maestro YAML에서는 `${GMARKET_ID}`, `${GMARKET_PASSWORD}`로 사용합니다.

## 참고

- Maestro Android: https://docs.maestro.dev/get-started/supported-platform/android
- Maestro Flows: https://docs.maestro.dev/maestro-flows
- Nested Flows: https://docs.maestro.dev/advanced/nested-flows
- Repeat: https://docs.maestro.dev/reference/commands-available/repeat
