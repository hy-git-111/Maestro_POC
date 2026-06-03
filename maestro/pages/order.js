// Maestro YAML Flow에서 재사용하는 주문 화면 문구/selector 정의.
output.order = {
  pageTitle: "주문하기",
  
  paymentButton: "payment-button",
  checkAdress: "이 배송지 맞나요?",
  continueOrder: "맞아요!.*",
  waitingMessage: "지금 결제 중!"
}

output.payment = {
  generalPayment: ".*일반결제.*",
  byBankTransfer: "무통장 입금",
  bankNames: [
    "우리은행",
    "신한은행",
    "하나은행",
    "sc은행",
    "국민은행",
    "우체국",
    "기업은행",
    "농협",
    "외환은행",
    "부산은행"
  ]
}

output.orderComplete = {
  pageTitle: "주문완료",
  orderHistoryButton: "주문내역 보기"
}
