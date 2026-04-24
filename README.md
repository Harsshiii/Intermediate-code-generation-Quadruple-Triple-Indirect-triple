# Intermediate Code Generation – Quadruple, Triple, Indirect Triple

## 📌 Overview
This project demonstrates different intermediate representations used in compiler design:

- Quadruples
- Triples
- Indirect Triples

---

## 🧠 Representations

### Quadruple
Format:
(op, arg1, arg2, result)

### Triple
Format:
(index: op, arg1, arg2)

### Indirect Triple
Uses a pointer table to refer to triples.

---

## 🚀 Features
- Converts infix expressions to intermediate representations
- Generates Quadruples, Triples, Indirect Triples
- Uses operator precedence

---

## 🛠️ How to Run

```bash
python ir.py