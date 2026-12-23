"""Chuyển đoạn LaTeX (đề toán) thành lời đọc tiếng Việt cho giọng AI.

Chỉ phủ các lệnh hay gặp trong đề; lệnh lạ bị bỏ qua.
"""

import re

LENH = {
    "bot": " vuông góc với ", "perp": " vuông góc với ", "parallel": " song song với ", "equiv": " trùng với ",
    "cdot": " nhân ", "times": " nhân ", "iff": ", tương đương ", "Leftrightarrow": ", tương đương ",
    "implies": ", suy ra ", "Rightarrow": ", suy ra ", "in": " thuộc ", "le": " nhỏ hơn hoặc bằng ",
    "leq": " nhỏ hơn hoặc bằng ", "ge": " lớn hơn hoặc bằng ", "geq": " lớn hơn hoặc bằng ",
    "ne": " khác ", "neq": " khác ", "pm": " cộng trừ ", "cos": " cốt ", "sin": " sin ", "tan": " tang ",
    "cot": " cô tang ", "alpha": " an pha ", "beta": " bê ta ", "pi": " pi ", "Delta": " đen ta ",
    "triangle": " tam giác ", "circ": " độ ",
}


def nhom(s, i):
    """s[i] là '{' hoặc ngay trước nó có dấu cách: trả về (nội dung, vị trí sau '}')."""
    while i < len(s) and s[i] in " \n\t":
        i += 1
    if i >= len(s) or s[i] != "{":
        return s[i:i + 1], i + 1
    sau, j = 1, i + 1
    while j < len(s) and sau:
        if s[j] == "\\":
            j += 2
            continue
        sau += {"{": 1, "}": -1}.get(s[j], 0)
        j += 1
    return s[i + 1:j - 1], j


def thay_lenh(s, ten, so_doi, ham):
    while (m := re.search(rf"\\{ten}(?![a-zA-Z])", s)):
        doi, j = [], m.end()
        for _ in range(so_doi):
            noi, j = nhom(s, j)
            doi.append(noi)
        s = s[:m.start()] + ham(*doi) + s[j:]
    return s


def toan(s):
    s = re.sub(r"\\(left|right)(?![a-zA-Z])", "", s)
    s = re.sub(r"\^\s*\{?\s*\\circ\s*\}?", " độ ", s)
    s = thay_lenh(s, "text", 1, lambda a: " mét " if a.strip() == "m" else f" {a} ")
    s = thay_lenh(s, "[dt]?frac", 2, lambda a, b: f" {a} phần {b} ")
    s = thay_lenh(s, "sqrt", 1, lambda a: f" căn {a} ")
    s = thay_lenh(s, "vec", 1, lambda a: f" véc tơ {a} ")
    s = thay_lenh(s, "overrightarrow", 1, lambda a: f" véc tơ {a} ")
    s = thay_lenh(s, "widehat", 1, lambda a: f" góc {a} ")
    # [a; b] và (a; b) là đoạn, khoảng
    s = re.sub(r"\[([^\[\];]*);([^\[\];]*)\]", r" đoạn từ \1 đến \2 ", s)
    s = re.sub(r"\(([^();]*);([^();]*)\)", r" khoảng từ \1 đến \2 ", s)
    s = re.sub(r"\(\s*([A-Z]'?(?:[A-Z]'?){2,})\s*\)", r" mặt phẳng \1 ", s)
    s = re.sub(r"\\cos\s*\(([^(),]+),([^(),]+)\)", r" cốt góc giữa \1 và \2 ", s)
    s = re.sub(r"\(([^(),]+),([^(),]+)\)", r" góc giữa \1 và \2 ", s)
    s = re.sub(r"\|([^|]+)\|", r" trị tuyệt đối của \1 ", s)
    s = re.sub(r"\^\s*\{?2\}?", " bình phương ", s)
    s = re.sub(r"\\([a-zA-Z]+)", lambda m: LENH.get(m[1], " "), s)
    s = s.replace("'", " phẩy ").replace("=", " bằng ").replace("+", " cộng ").replace("-", " trừ ")
    s = s.replace("<", " nhỏ hơn ").replace(">", " lớn hơn ")
    # đọc rời từng chữ cái: AB -> A B (chỉ các chữ in hoa liền nhau)
    s = re.sub(r"(?<![^\W\d_])[A-Z]{2,}(?![^\W\d_])", lambda m: " ".join(m[0]), s)
    s = re.sub(r"(\d)\s*a(?![^\W\d_])", r"\1 a", s)
    return re.sub(r"[{}()\\$]", " ", s)


def doc_so(s):
    s = re.sub(r"\\begin\{(center|tikzpicture)\}.*?\\end\{\1\}", " ", s, flags=re.S)
    s = re.sub(r"\\(begin|end)\{[^}]*\}", " ", s)
    s = re.sub(r"\\\[(.*?)\\\]", lambda m: f". {toan(m[1])} ", s, flags=re.S)
    s = re.sub(r"\$(.*?)\$", lambda m: f" {toan(m[1])} ", s, flags=re.S)
    s = thay_lenh(s, "text(?:bf|it)", 1, lambda a: a)
    s = re.sub(r"\\[a-zA-Z]+|[{}\\~]", " ", s)
    s = " ".join(s.split())
    s = re.sub(r"\s+([,.:;?])", r"\1", s)
    s = re.sub(r"\b(đoạn|khoảng|góc) \1\b", r"\1", s)
    s = re.sub(r"\bvectơ véc tơ\b", "véc tơ", s)
    return re.sub(r"([.:;?,])(?:\s*\.)+", r"\1", s)
