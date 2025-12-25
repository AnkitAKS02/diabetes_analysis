async function predict() {
  const data = {
    pregnancies: Number(document.getElementById("preg").value),
    glucose: Number(document.getElementById("glucose").value),
    bp: Number(document.getElementById("bp").value),
    skin: Number(document.getElementById("skin").value),
    insulin: Number(document.getElementById("insulin").value),
    bmi: Number(document.getElementById("bmi").value),
    dpf: Number(document.getElementById("dpf").value),
    age: Number(document.getElementById("age").value),
  };

  const res = await fetch("http://127.0.0.1:8000/predict", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify(data)
  });

  const result = await res.json();

  document.getElementById("result").innerHTML = `
    Prediction: <b>${result.prediction === 1 ? "Diabetic" : "Non-Diabetic"}</b><br>
    Diabetic Probability: ${result.prob_diabetic}%<br>
    Non-Diabetic Probability: ${result.prob_nondiabetic}%
  `;
}
