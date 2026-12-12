# Sistema de Gestão de Notas
def saudacao():
    return 'Bem-vindo ao Sistema de Notas'
if __name__ == '__main__':
    print(saudacao())
from notas import calcular_media, verificar_aprovacao
from validacoes import validar_nota, validar_nome
