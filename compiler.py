
import re

class WhileCompiler:
    def __init__(self, source):
        self.source = source
        self.tokens = []
        self.temp = 1
        self.label = 1

    def lexical_analysis(self):
        pattern = r'while|[A-Za-z_]\w*|\d+|<=|>=|==|!=|[(){};+<>=+-]'
        self.tokens = re.findall(pattern, self.source)
        return self.tokens

    def syntax_analysis(self):
        t = self.tokens
        if len(t) < 14 or t[0] != "while":
            raise SyntaxError("Program bukan while yang valid")
        ast = {
            "type":"While",
            "condition":{"left":t[2],"op":t[3],"right":t[4]},
            "body":{"assign":t[7],"expr":[t[9],t[10],t[11]]}
        }
        return ast

    def semantic_analysis(self, ast):
        if not ast["condition"]["left"].isidentifier():
            raise Exception("Variabel tidak valid")
        return "Semantic Analysis: VALID"

    def new_label(self):
        x=f"L{self.label}"
        self.label+=1
        return x

    def new_temp(self):
        x=f"t{self.temp}"
        self.temp+=1
        return x

    def generate_TAC(self, ast):
        l1=self.new_label()
        l2=self.new_label()
        t=self.new_temp()
        c=ast["condition"]
        e=ast["body"]["expr"]
        a=ast["body"]["assign"]
        tac=[
            f"{l1}:",
            f"ifFalse {c['left']} {c['op']} {c['right']} goto {l2}",
            f"{t} = {e[0]} {e[1]} {e[2]}",
            f"{a} = {t}",
            f"goto {l1}",
            f"{l2}:"
        ]
        return "\n".join(tac)

source = "while ( x < 10 ) { x = x + 1 ; }"
compiler = WhileCompiler(source)

print("=== LEXICAL ANALYSIS ===")
tokens = compiler.lexical_analysis()
print(tokens)

print("\n=== AST ===")
ast = compiler.syntax_analysis()
print(ast)

print("\n=== SEMANTIC ===")
print(compiler.semantic_analysis(ast))

print("\n=== THREE ADDRESS CODE ===")
print(compiler.generate_TAC(ast))
