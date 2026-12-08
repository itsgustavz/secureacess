import time

# Cabeçalho
print('=' *30)
print('SECUREACESS v1.0 ||')
print('=' *30)

# Credenciais cadastradas
usuario_correto = 'gustavo'
senha_correta = 'admin1234'

# input -> Entrada de credenciais
usuario = input('[LOGIN] Usuário: ')
senha = input('[LOGIN] Senha: ')

# Validação
if usuario_correto == usuario and senha_correta == senha:
    print('Acesso autorizado!')
    time.sleep(2)
    print('Bem-vindo ao sistema!')
else:
    print('Acesso negado!')
    time.sleep(1)
    print('Usuário ou senha incorretos.')
    time.sleep(2)
    print('Encerrando SecureAcess...')