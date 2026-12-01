import json

FORMATS = {
    "Markdown": ("md", "text/markdown"),
    "JSON": ("json", "application/json"),
    "Bullet points": ("txt", "text/plain"),
}


def render(data, output_format):
    if output_format == "JSON":
        return json.dumps(data, indent=2, ensure_ascii=False)
    markdown = output_format == "Markdown"
    blocks = []

    def section(label, value):
        heading = f"## {label}" if markdown else label.upper()
        blocks.append(heading + "\n" + value)

    for key, value in data.items():
        label = key.replace("_", " ").capitalize()
        if key == "sections":
            for group in value:
                section(
                    group["heading"],
                    "\n".join("- " + point for point in group["points"]),
                )
        elif key == "checklist":
            rows = []
            for task in value:
                if markdown and task["status"].lower() in {
                    "pending",
                    "completed",
                    "done",
                }:
                    mark = " " if task["status"].lower() == "pending" else "x"
                    rows.append(f"- [{mark}] {task['item']}")
                else:
                    rows.append(f"- {task['item']} ({task['status']})")
            section(label, "\n".join(rows) or "None")
        elif isinstance(value, list):
            rows = []
            for item in value:
                if isinstance(item, dict):
                    item = " · ".join(
                        f"{field.replace('_', ' ')}: {detail}"
                        for field, detail in item.items()
                    )
                rows.append("- " + item)
            section(label, "\n".join(rows) or "None")
        else:
            section(label, str(value))
    return "\n\n".join(blocks)
