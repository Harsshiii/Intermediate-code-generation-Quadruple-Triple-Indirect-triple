class IRGenerator:
    def __init__(self):
        self.temp_count = 0
        self.quadruples = []
        self.triples = []
        self.indirect = []
        self.triple_index = 0

    def new_temp(self):
        self.temp_count += 1
        return f"t{self.temp_count}"

    def generate(self, expression):
        """
        Example input: a = b + c * d
        """

        lhs, rhs = expression.split("=")
        lhs = lhs.strip()
        tokens = rhs.strip().split()

        # Operator precedence
        precedence = {"*": 2, "/": 2, "+": 1, "-": 1}

        # Infix → Postfix
        output = []
        ops = []

        for token in tokens:
            if token.isalnum():
                output.append(token)
            else:
                while ops and precedence.get(ops[-1], 0) >= precedence[token]:
                    output.append(ops.pop())
                ops.append(token)

        while ops:
            output.append(ops.pop())

        # Generate IR
        stack = []

        for token in output:
            if token.isalnum():
                stack.append(token)
            else:
                op2 = stack.pop()
                op1 = stack.pop()

                # 🔹 Quadruple
                temp = self.new_temp()
                self.quadruples.append((token, op1, op2, temp))

                # 🔹 Triple
                self.triples.append((token, op1, op2))
                triple_ref = f"({self.triple_index})"
                self.triple_index += 1

                stack.append(temp)

        # Final assignment
        final = stack.pop()
        self.quadruples.append(("=", final, "", lhs))
        self.triples.append(("=", final, lhs))

        # Indirect triples (just index mapping)
        self.indirect = list(range(len(self.triples)))

    def display(self):
        print("\n🔹 Quadruples:")
        for i, q in enumerate(self.quadruples):
            print(f"{i}: {q}")

        print("\n🔹 Triples:")
        for i, t in enumerate(self.triples):
            print(f"{i}: {t}")

        print("\n🔹 Indirect Triples (Pointer Table):")
        print(self.indirect)


if __name__ == "__main__":
    ir = IRGenerator()

    expr = input("Enter expression (space-separated): ")
    ir.generate(expr)
    ir.display()