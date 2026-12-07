# OpsTrack API

A OpsTrack API é uma aplicação web simples feita em Python com Flask.
Ela oferece rotas para consultar o status do serviço e acessar informações sobre ajuda, usuários e equipe.

## Pré-requisitos

- Python 3.12 ou superior, com `pip` e `venv`.
- Git. No Windows, use o Git Bash para executar os comandos abaixo.

## Configurando o ambiente

Clone o repositório, crie o ambiente virtual e ative-o.

```bash
git clone https://github.com/BentoDuarte/opstack-api.git
cd opstack-api
python3 -m venv venv
source venv/bin/activate
```

No Windows, use `py -3 -m venv venv` para criar o ambiente e `source venv/Scripts/activate` para ativá-lo no Git Bash.

Instale as dependências da API e o Flake8 dentro do ambiente virtual.

```bash
python -m pip install -r requirements-dev.txt
```

Na raiz do projeto, instale o hook local de pré-commit. Cada pessoa da equipe deve repetir este passo depois de clonar o repositório.

```bash
cat > .git/hooks/pre-commit <<'HOOK'
#!/bin/sh
if [ -x venv/bin/python ]; then
    exec venv/bin/python -m flake8 main.py
fi
exec venv/Scripts/python.exe -m flake8 main.py
HOOK
chmod +x .git/hooks/pre-commit
```

Execute `.git/hooks/pre-commit` para testar o hook sem criar um commit. Se houver problemas de estilo, ele lista as ocorrências e retorna um erro.

## Executando a aplicação

Com o ambiente virtual ativo, inicie a API.

```bash
python main.py
```

Abra [http://127.0.0.1:5000/](http://127.0.0.1:5000/) no navegador para conferir o status do serviço. Você também pode testar as rotas `/help`, `/usuarios`, `/sobre` e `/equipe`. Para encerrar o servidor, pressione `Ctrl+C` no terminal.

## Qualidade de código

Execute o Flake8 manualmente com o ambiente virtual ativo.

```bash
python -m flake8 main.py
```

Antes de cada commit, o hook executa o Flake8 no `main.py` da pasta de trabalho. Se a verificação falhar, o Git bloqueia o commit.

## Rodando os testes

Com o ambiente virtual ativo e as dependências de `requirements-dev.txt` instaladas, execute:

```bash
python -m pytest
```

O `pytest.ini` configura a coleta em `tests/` e exibe a cobertura de `main.py` com as linhas que ficaram sem teste. A meta mínima é de **90%**. A suíte cobre as cinco rotas e respostas de erro HTTP. O mínimo de 90% mantém a maior parte do código sob teste e permite que o bloco de inicialização do servidor fique fora dos testes, que usam o cliente do Flask. Uma cobertura abaixo da meta faz o comando falhar.

Em pushes e Pull Requests, o GitHub Actions roda o mesmo comando e verifica o estilo com o Flake8 no Python 3.12.

## Como contribuir

Crie uma branch a partir da `main` atualizada.

```bash
git switch main
git pull --ff-only
git switch -c melhoria/descricao-da-alteracao
```

Faça as alterações, execute o Flake8 e prepare o commit com os arquivos que você editou. Para uma alteração na API, use os comandos abaixo.

```bash
python -m flake8 main.py
git add main.py
git commit -m "Descreve a alteração na API"
git push -u origin melhoria/descricao-da-alteracao
```

No GitHub, abra um Pull Request da sua branch para a `main`. Descreva o que mudou e como você testou. Se você só tiver permissão de leitura, faça um fork e use a branch do seu fork como origem do Pull Request.
