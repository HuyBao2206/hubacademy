"""Render declarative lesson blocks as accessible HTML, with no client libraries."""
from html import escape
from math import isfinite


def labels(values):
    if not values or not all(isinstance(x, str) and x.strip() for x in values):
        raise ValueError("Cần danh sách nhãn có nội dung")
    return [escape(x) for x in values]


def chart(kind, data):
    xs = labels(data["labels"])
    ys = data["values"]
    if len(xs) != len(ys) or not all(isfinite(y) for y in ys) or len(xs) < 2:
        raise ValueError("Cần ít nhất hai cặp nhãn và giá trị hữu hạn")
    low, high = min(0, *ys), max(0, *ys)
    def y_pos(y):
        return 155 - 140 * (y - low) / (high - low or 1)

    base = y_pos(0)
    shapes, points, legend = [], [], []
    step = 480 / len(xs)
    for i, (label, y) in enumerate(zip(xs, ys), 1):
        x, top = (i - .5) * step, y_pos(y)
        points.append(f"{x:g},{top:g}")
        if kind == "bar":
            width = min(step * .55, 55)
            shapes.append(f'<rect x="{x-width/2:g}" y="{min(top,base):g}" '
                          f'width="{width:g}" height="{abs(base-top):g}" rx="2"/>')
        else:
            shapes.append(f'<circle cx="{x:g}" cy="{top:g}" r="5"/>')
        shapes.append(f'<text x="{x:g}" y="177" text-anchor="middle">{i}</text>')
        legend.append(f'<li>{label} <b>{y}</b></li>')
    if kind == "line":
        shapes.append(f'<polyline points="{" ".join(points)}" stroke="currentColor" stroke-width="3" fill="none"/>')
    return f'''<div class="chart"><svg viewBox="0 0 480 190" style="min-width:{len(xs)*34}px" aria-hidden="true">
        <path d="M0 {base:g}h480" stroke="currentColor" opacity=".55"/>
        {''.join(shapes)}</svg></div><ol class="legend">{''.join(legend)}</ol>'''


def block(data, terms):
    kind, title = data["type"], escape(data["title"])
    if kind == "term":
        anchor = f"term-{len(terms)+1}"
        terms.append(dict(title=data["title"], summary=data["text"], anchor=anchor))
        return f'''<aside id="{anchor}" class="term"><dfn>{title}</dfn>
        {escape(data["text"])} <a href="#ref-{int(data["source"])}">[{int(data["source"])}]</a></aside>'''
    if kind == "reflect":
        return f'''<details class="reflect"><summary>{title}<small>Mở phần giải thích</small></summary>
        <p>{escape(data["text"])}</p></details>'''
    if kind == "quiz":
        choices, feedback = labels(data["options"]), labels(data["feedback"])
        if len(choices) != len(feedback) or not 1 <= data["answer"] <= len(choices):
            raise ValueError("Kiểm tra đáp án và phản hồi")
        buttons = "".join(f'<button data-correct="{str(i==data["answer"]).lower()}" '
                          f'data-reply="{feedback[i-1]}">{v}</button>' for i,v in enumerate(choices,1))
        return f'<fieldset class="quiz"><legend>{title}</legend>{buttons}<output></output></fieldset>'
    if kind in ("line", "bar"):
        body = chart(kind, data)
    elif kind in ("flow", "cause", "timeline", "relation", "tree"):
        items = labels(data["children"] if kind == "tree" else data["items"])
        root = f'<strong>{escape(data["root"])}</strong>' if kind == "tree" else ""
        body = root + '<ol>' + ''.join(f'<li>{x}</li>' for x in items) + '</ol>'
    elif kind == "product":
        maximum, value, rate = data["max"], data["value"], data["rate"]
        if not (isinstance(maximum, int) and isinstance(value, int) and 0 <= value <= maximum and isfinite(rate)):
            raise ValueError("Khoảng giá trị không hợp lệ")
        body = f'''<label>{escape(data["label"])}
        <input type="range" min="0" max="{maximum}" value="{value}" data-rate="{rate}" data-unit="{escape(data["unit"])}"></label>
        <output>{value} × {rate} = {value*rate} {escape(data["unit"])}</output>'''
    else:
        raise ValueError(f"Khối không hợp lệ: {kind}")
    return f'<figure class="widget {kind}"><figcaption>{title}</figcaption>{body}</figure>'
