# BMI 계산기 (Flask)

키(cm)와 몸무게(kg)를 입력받아 BMI를 계산하고 대한비만학회 기준으로 판정 결과를 보여주는 웹 애플리케이션입니다.

## 기능

- 키·몸무게 입력 → BMI 계산 (소수 1자리)
- 판정: 저체중 / 정상 / 과체중 / 비만 / 고도비만
- 잘못된 입력(0 이하, 숫자 아님)에 대한 에러 처리

## 실행 방법

```bash
pip install -r requirements.txt
python app.py
```

브라우저에서 http://127.0.0.1:5000 접속

## 구성

| 파일 | 역할 |
|------|------|
| `app.py` | Flask 서버 + BMI 계산 로직 |
| `templates/index.html` | 입력 폼 + 결과 화면 |
| `requirements.txt` | 의존성 (Flask>=3.0) |
