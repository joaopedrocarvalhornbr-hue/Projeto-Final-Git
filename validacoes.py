def validar_nota(nota):
    if nota < 0 or nota > 10:
        raise ValueError("A nota deve estar entre 0 e 10.")
    return True

def validar_nome(nome):
    if not nome or len(nome.strip()) < 2:
        raise ValueError("Nome do aluno invalido.")
    return True
