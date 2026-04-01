# Sistema de Gerenciamento de Biblioteca 📚

Projeto final do curso **Python Intermediário: POO, Arquivos e Módulos** da plataforma [DestinoDev](https://destinodev.com).

## Sobre o Projeto

Sistema de gerenciamento de biblioteca que demonstra os conceitos centrais de Python intermediário:

- **Programação Orientada a Objetos**: classes abstratas, herança, encapsulamento, polimorfismo
- **Arquivos e I/O**: persistência em JSON usando `pathlib` e gerenciadores de contexto
- **Módulos e Pacotes**: estrutura de pacote Python com separação por responsabilidade

## Tecnologias

- Python 3.10+
- python-dotenv
- unittest (testes)

## Estrutura do Projeto

```
biblioteca/
├── main.py                          # Ponto de entrada
├── requirements.txt
├── .env.example                     # Template de configuração
├── .gitignore
├── data/                            # Dados persistidos (gerado em runtime)
│   ├── acervo.json
│   └── emprestimos.json
├── src/
│   ├── models/
│   │   ├── item.py                  # ItemAcervo (ABC), Livro, Revista, DVD
│   │   └── usuario.py               # Usuario (ABC), UsuarioComum, UsuarioPesquisador
│   ├── services/
│   │   ├── acervo_service.py        # Lógica de negócios do acervo
│   │   └── emprestimo_service.py    # Lógica de empréstimos e devoluções
│   ├── storage/
│   │   └── json_storage.py          # Persistência genérica em JSON
│   └── ui/
│       └── cli.py                   # Interface de linha de comando
└── tests/
    └── test_models.py               # Testes unitários dos modelos
```

## Conceitos Demonstrados

### POO
| Conceito | Onde |
|----------|------|
| Classe Abstrata (ABC) | `ItemAcervo`, `Usuario` |
| Herança | `Livro`, `Revista`, `DVD`, `UsuarioComum`, `UsuarioPesquisador` |
| Encapsulamento | Atributos `_privados`, `@property` |
| Polimorfismo | `tipo()`, `to_dict()`, `from_dict()` em todas as subclasses |
| Dunder Methods | `__str__`, `__repr__` |

### Arquivos & I/O
- `JSONStorage` usa `pathlib.Path` para operações de arquivo
- Criação automática de diretórios com `mkdir(parents=True, exist_ok=True)`
- Tratamento de exceções (`JSONDecodeError`, `FileNotFoundError`)

### Módulos & Pacotes
- Importações relativas entre módulos do pacote `src`
- Factory pattern (`ITEM_FACTORY`) para instanciar objetos a partir de JSON
- Injeção de dependências no `main.py`

## Configuração

```bash
# 1. Clonar o repositório
git clone <url>
cd python-intermediario-poo-arquivos-e-modulos

# 2. Criar ambiente virtual
python -m venv venv
source venv/bin/activate   # Linux/Mac
# venv\Scripts\activate    # Windows

# 3. Instalar dependências
pip install -r requirements.txt

# 4. Configurar variáveis de ambiente
cp .env.example .env
# Editar .env conforme necessário

# 5. Executar
python main.py
```

## Executar Testes

```bash
python -m pytest tests/ -v
# ou
python -m unittest discover tests -v
```

## Uso

O sistema apresenta um menu interativo:

```
==================================================
         📚  SISTEMA DE GERENCIAMENTO DE BIBLIOTECA
==================================================

  [1] Acervo
  [2] Empréstimos
  [3] Relatórios
  [0] Sair
```

### Acervo
- Listar todos os itens
- Buscar por título
- Adicionar livros
- Filtrar disponíveis

### Empréstimos
- Realizar novo empréstimo
- Registrar devolução
- Visualizar empréstimos ativos
- Identificar itens em atraso

## Expandindo o Projeto

Sugestões para praticar mais:

1. **Nova entidade**: adicione classe `Artigo` ou `Periodico` herdando de `ItemAcervo`
2. **Persistência de usuários**: crie `UsuarioService` com JSONStorage
3. **Relatórios em CSV**: exporte o histórico de empréstimos para CSV
4. **Multas**: calcule multas por dia de atraso em `EmprestimoService`
5. **Busca avançada**: filtre por tipo, autor, ano, disponibilidade
6. **Interface web**: substitua o CLI por uma API FastAPI

---

Curso: **Python Intermediário: POO, Arquivos e Módulos** · [DestinoDev](https://destinodev.com)
