# OOO Seed 1기 공지와 작업 노트

https://lee3q.github.io/ooo-seed-notes/ · main 브랜치의 docs/가 공개됩니다.

## 회차를 바꿀 때

1. session.json에서 일정·장소·현장 안내와 prepare(사전에 읽고 실습할 내용)를 갱신합니다.
2. reading은 [원문 파일 번호, 표시 순서, 안내 제목, 원문 주소]입니다. articles/의 UTF-8 원문은 첫 줄이 제목입니다. 기존 번호는 발표 QR과 연결되므로 재사용하지 않습니다. 이전 회차의 읽기 항목을 뺄 때에도 기존 앵커를 유지하도록 보관 영역을 먼저 마련합니다.
3. courses, slides, channels는 [이름, 설명, 주소]입니다. 초대 URL이나 개인정보를 기록하지 않습니다.
4. python3 build.py 실행 후 원문과 링크를 확인하고 docs/index.html을 원본 변경과 함께 반영합니다.
