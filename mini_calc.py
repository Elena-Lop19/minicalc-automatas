import sys


class CompilerError(Exception):
    def __init__(self, line, col, message):
        self.line = line
        self.col = col
        self.message = message
        super().__init__(f"Error [Línea {line}, Columna {col}]: {message}")


class Token:
    def __init__(self, token_type, lexeme, line, col):
        self.type = token_type
        self.lexeme = lexeme
        self.line = line
        self.col = col

    def __repr__(self):
        return f'<{self.type}, "{self.lexeme}", {self.line}, {self.col}>'


class Lexer:
    def __init__(self, source_code):
        self.source = source_code
        self.pos = 0
        self.line = 1
        self.col = 1
        self.tokens = []

    def current_char(self):
        if self.pos < len(self.source):
            return self.source[self.pos]
        return None

    def advance(self):
        ch = self.current_char()
        if ch == "\n":
            self.line += 1
            self.col = 1
        else:
            self.col += 1
        self.pos += 1
        return ch

    def tokenize(self):
        single_chars = {
            "=": "OP_ASSIGN",
            "+": "OP_ADD",
            "-": "OP_SUB",
            "*": "OP_MUL",
            "/": "OP_DIV",
            "(": "PUNCT_LPAREN",
            ")": "PUNCT_RPAREN",
            ";": "PUNCT_SEMI",
        }

        while self.pos < len(self.source):
            ch = self.current_char()

            if ch in (" ", "\t", "\r", "\n"):
                self.advance()
                continue

            start_line = self.line
            start_col = self.col

            if "a" <= ch <= "z":
                lexeme = ""

                # Recorrer las letras del identificador
                while self.current_char() is not None:
                    current = self.current_char()

                    # Detectar mayúsculas en su posición exacta
                    if "A" <= current <= "Z":
                        raise CompilerError(
                            self.line,
                            self.col,
                            f"caracter no permitido '{current}' (letra mayúscula)"
                        )

                    # Finalizar si el carácter no es una letra minúscula
                    if not ("a" <= current <= "z"):
                        break

                    lexeme += self.advance()

                if lexeme == "print":
                    self.tokens.append(Token("KW_PRINT", lexeme, start_line, start_col))
                elif len(lexeme) == 1 and "a" <= lexeme <= "z":
                    self.tokens.append(Token("ID", lexeme, start_line, start_col))
                else:
                    raise CompilerError(
                        start_line,
                        start_col,
                        f"identificador no válido '{lexeme}' (solo se permite una letra minúscula o 'print')"
                    )
                continue

            if "0" <= ch <= "9":
                lexeme = ""
                while self.current_char() is not None and "0" <= self.current_char() <= "9":
                    lexeme += self.advance()
                self.tokens.append(Token("NUM", lexeme, start_line, start_col))
                continue

            if ch in single_chars:
                self.advance()
                self.tokens.append(Token(single_chars[ch], ch, start_line, start_col))
                continue

            raise CompilerError(start_line, start_col, f"caracter no permitido '{ch}'")

        # Registrar la posición real del fin del archivo
        self.tokens.append(Token("EOF", "", self.line, self.col))
        
        return self.tokens


class Parser:
    def __init__(self, tokens):
        self.tokens = tokens
        self.pos = 0

    def current_token(self):
        if self.pos < len(self.tokens):
            return self.tokens[self.pos]
        return None

    def consume(self, expected_type=None):
        token = self.current_token()

        # Detectar el fin del archivo
        if token.type == "EOF":
            raise CompilerError(
                token.line,
                token.col,
                f"fin inesperado de archivo; se esperaba {expected_type}"
            )

        # Verificar el tipo de token esperado
        if expected_type and token.type != expected_type:
            raise CompilerError(
                token.line,
                token.col,
                f"se esperaba {expected_type}, pero se encontró '{token.lexeme}'"
            )

        self.pos += 1
        return token

    def parse(self):
        self.programa()

        # Verificar que se procesó todo el programa
        if self.current_token().type != "EOF":
            tok = self.current_token()
            raise CompilerError(
                tok.line,
                tok.col,
                f"token inesperado '{tok.lexeme}'"
            )
        
    def programa(self):
        self.lista_sentencias()

    def lista_sentencias(self):
        # Procesar sentencias hasta llegar al fin del archivo
        while self.current_token().type != "EOF":
            self.sentencia()

    def sentencia(self):
        tok = self.current_token()
        if tok.type == "ID":
            self.consume("ID")
            self.consume("OP_ASSIGN")
            self.expresion()
            self.consume("PUNCT_SEMI")
        elif tok.type == "KW_PRINT":
            self.consume("KW_PRINT")
            self.expresion()
            self.consume("PUNCT_SEMI")
        else:
            raise CompilerError(
                tok.line,
                tok.col,
                f"inicio de sentencia no válido '{tok.lexeme}' (se esperaba un identificador o 'print')"
            )

    def expresion(self):
        self.termino()
        self.expresion_prima()

    def expresion_prima(self):
        while self.current_token() is not None and self.current_token().type in ("OP_ADD", "OP_SUB"):
            self.consume()
            self.termino()

    def termino(self):
        self.factor()
        self.termino_prima()

    def termino_prima(self):
        while self.current_token() is not None and self.current_token().type in ("OP_MUL", "OP_DIV"):
            self.consume()
            self.factor()

    def factor(self):
        tok = self.current_token()
        if tok.type == "EOF":
            raise CompilerError(
                tok.line,
                tok.col,
                "se esperaba una expresión, pero terminó el archivo"
            )
        
        if tok.type == "PUNCT_LPAREN":
            self.consume("PUNCT_LPAREN")
            self.expresion()
            self.consume("PUNCT_RPAREN")
        elif tok.type == "ID":
            self.consume("ID")
        elif tok.type == "NUM":
            self.consume("NUM")
        else:
            raise CompilerError(
                tok.line,
                tok.col,
                f"factor no válido '{tok.lexeme}' (se esperaba '(', identificador o número)"
            )


def main():
    print("========================================")
    print("  COMPILADOR MINIMALISTA MINI-CALC")
    print("========================================\n")

    if len(sys.argv) < 2:
        print("Uso: python mini_calc.py <archivo.calc>")
        sys.exit(1)

    filepath = sys.argv[1]

    try:
        with open(filepath, "r", encoding="utf-8") as f:
            source_code = f.read()
    except FileNotFoundError:
        print(f"Error: No se encontró el archivo '{filepath}'.")
        sys.exit(1)

    try:
        print("=== INICIO DE ANÁLISIS LÉXICO ===")
        lexer = Lexer(source_code)
        tokens = lexer.tokenize()
        # Mostrar únicamente los tokens del lenguaje
        for token in tokens:
            if token.type != "EOF":
                print(token)

        print("\n=== INICIO DE ANÁLISIS SINTÁCTICO ===")
        parser = Parser(tokens)
        parser.parse()
        print("El análisis sintáctico finalizó exitosamente sin errores.")

    except CompilerError as e:
        print(e)
        sys.exit(1)


if __name__ == "__main__":
    main()
