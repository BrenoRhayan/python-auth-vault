# Python Auth Vault

Aplicação desktop em Python com interface gráfica (`tkinter`) para registo de utilizadores, autenticação por hash e verificação em duas etapas com código dinâmico.

## Funcionalidades

* **Registo de utilizadores:** impede nomes duplicados, valida regras de senha (mínimo de 10 caracteres, letra minúscula, número e sem espaços) e guarda `usuario:sha256_hash` em `usuarios.txt`.
* **Autenticação:** compara as credenciais digitadas com o hash SHA-256 armazenado.
* **Verificação em duas etapas:** gera um código aleatório com `secrets.token_hex(3)` após o login válido e só exibe o conteúdo de `secreto.txt` quando o código confere.

## Como executar

Certifica-te de que tens o Python instalado e que os ficheiros `Interface_secret.py` e `secreto.txt` estão na mesma pasta. No terminal, executa:

```bash
python Interface_secret.py
