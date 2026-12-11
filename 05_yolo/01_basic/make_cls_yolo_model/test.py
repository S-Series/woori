# exp1~3 의 best.pt 를 test 데이터로 최종 평가
# 실행: 실습 폴더에서  python test.py
# 주의: test 결과를 보고 모델 선택이나 설정을 바꾸지 않는다 (선택은 val 로 이미 끝남: exp2)

from ultralytics import YOLO

if __name__ == "__main__":
    results = {}
    for name in ["exp1", "exp2", "exp3"]:
        model = YOLO(f"runs/classify/{name}/weights/best.pt")
        metrics = model.val(
            data="dataset", split="test", imgsz=256, device=0,
            name=f"{name}_test",
        )
        results[name] = metrics.top1

    print("\n=== test 정확도 (top1) ===")
    for name, acc in results.items():
        print(f"{name}: {acc:.1%}  ({round(acc * 42)}/42)")
