import itertools

expression = input("Digite a expressão lógica: ")

# 1. Extração inteligente de variáveis (ignora and, or, not)
operadores = {'and', 'or', 'not'}
# Filtra apenas palavras e remove os operadores lógicos
palavras = "".join(c if c.isalpha() else " " for c in expression).split()
variables = sorted(set(v for v in palavras if v.lower() not in operadores))

print("\nTabela Verdade para:", expression)
print(" | ".join(variables) + " | Resultado")
print("-" * (len(variables) * 4 + 12))

# 2. Geração da Tabela
for values in itertools.product([False, True], repeat=len(variables)):
    context = dict(zip(variables, values))
    
    try:
        # O eval usa o dicionário 'context' para substituir as letras pelos valores
        result = eval(expression, {"__builtins__": None}, context)
        
        row = " | ".join(['T' if context[var] else 'F' for var in variables])
        row += " | " + ('T' if result else 'F')
        print(row)
    except NameError as e:
        print(f"Erro: Variável não reconhecida. {e}")
        break