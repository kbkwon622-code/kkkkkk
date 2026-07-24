from flask import Flask, render_template, request

app = Flask(__name__)


def calculate_bmi(height_cm, weight_kg):
    """키(cm)와 몸무게(kg)로 BMI를 계산한다."""
    height_m = height_cm / 100
    bmi = weight_kg / (height_m ** 2)
    return round(bmi, 1)


def bmi_category(bmi):
    """BMI 값에 따른 판정 결과를 반환한다. (대한비만학회 기준)"""
    if bmi < 18.5:
        return "저체중"
    elif bmi < 23:
        return "정상"
    elif bmi < 25:
        return "과체중"
    elif bmi < 30:
        return "비만"
    else:
        return "고도비만"


@app.route("/", methods=["GET", "POST"])
def index():
    result = None
    error = None

    if request.method == "POST":
        try:
            height = float(request.form["height"])
            weight = float(request.form["weight"])

            if height <= 0 or weight <= 0:
                error = "키와 몸무게는 0보다 커야 합니다."
            else:
                bmi = calculate_bmi(height, weight)
                result = {
                    "bmi": bmi,
                    "category": bmi_category(bmi),
                    "height": height,
                    "weight": weight,
                }
        except (ValueError, KeyError):
            error = "올바른 숫자를 입력해 주세요."

    return render_template("index.html", result=result, error=error)


if __name__ == "__main__":
    app.run(debug=True)
