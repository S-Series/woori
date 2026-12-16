from ultralytics import solutions

app = solutions.SearchApp(
    device="cpu"
)

app.run(debug=True)