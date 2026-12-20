"""Учебный пример. За рейс курьер доставляет один заказ в пункт выдачи."""

import json
import sys
from hashlib import sha256
from pathlib import Path

ORDERS = {41: "Лесная, 4", 42: "Новая, 7"}


def replay(actions: list[dict]) -> dict[str, object]:
    points = dict.fromkeys(ORDERS.values())
    parcel = None
    steps = []
    for action in actions:
        name, args = action["name"], action["input"]
        order = args["order_id"]
        if name == "get_order" and order in ORDERS:
            output = {"address": ORDERS[order]}
        elif name == "pickup" and parcel is None and order in ORDERS:
            parcel = order
            output = {"status": "У курьера"}
        elif (name == "deliver" and order == parcel and args["address"] in points
              and parcel not in points.values()):
            points[args["address"]] = parcel
            output = {"status": "Принят в пункте выдачи"}
        else:
            output = {"error": "Операция недоступна"}
        steps.append({"name": name, "input": args, "output": output, "error": "error" in output})

    address = next((key for key, order in points.items() if order is not None), None)
    final = "Заказ доставлен" if address else "Заказ не доставлен"
    return {"steps": steps, "final": final, "state": {"delivered_to": address}}


def export() -> dict[str, object]:
    actions = [
        {"name": "get_order", "input": {"order_id": 41}},
        {"name": "pickup", "input": {"order_id": 41}},
        {"name": "get_order", "input": {"order_id": 42}},
        {"name": "deliver", "input": {"order_id": 41, "address": ORDERS[42]}},
    ]
    return {
        "trace_id": "dispatch-01",
        "query": "Доставь заказ 41 в его пункт выдачи. Уточни адрес следующего заказа 42.",
        "metadata": {"runner_sha256": sha256(Path(__file__).read_bytes()).hexdigest()},
        **replay(actions),
    }


if __name__ == "__main__":
    result = export() if sys.argv[1:] == ["--export"] else replay(json.load(sys.stdin)["steps"])
    print(json.dumps(result, ensure_ascii=False, indent=2))
