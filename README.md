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

Em pushes e Pull Requests, o GitHub Actions executa o Flake8 e os testes com cobertura no Python 3.12. Para rodar as mesmas verificações localmente:

```bash
python -m flake8 main.py tests
python -m pytest --cov=main --cov-report=term-missing
```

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
