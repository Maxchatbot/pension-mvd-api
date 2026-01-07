from flask import Flask, request, jsonify

app = Flask(__name__)


def calculate_pension(
    service_years,
    salary_position,
    salary_rank,
    bonus_service,
    region_coef
):
    allowance = salary_position + salary_rank
    allowance_with_bonus = allowance * (1 + bonus_service / 100)

    if service_years < 20:
        pension_percent = 0
    else:
        pension_percent = 50 + (service_years - 20) * 3
        if pension_percent > 85:
            pension_percent = 85

    pension = allowance_with_bonus * (pension_percent / 100) * region_coef
    return round(pension, 2)


@app.route("/calculate", methods=["POST"])
def calculate():
    data = request.json

    result = calculate_pension(
        service_years=float(data["service_years"]),
        salary_position=float(data["salary_position"]),
        salary_rank=float(data["salary_rank"]),
        bonus_service=float(data["bonus_service"]),
        region_coef=float(data["region_coef"]),
    )

    return jsonify({
        "pension": result
    })


if __name__ == "__main__":
    app.run(debug=True)