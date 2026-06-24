import joblib

model = joblib.load(
    "models/model.pkl"
)


def predict(
    speed,
    hold,
    flight
):

    result = model.predict([
        [
            speed,
            hold,
            flight
        ]
    ])[0]

    return {

        "risk":
        int(result) * 75,

        "status":
        (
            "High Risk"
            if result
            else
            "Low Risk"
        )

    }