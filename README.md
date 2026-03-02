# 💈 Goiabarber - Barbearia SaaS

Sistema SaaS para gerenciamento de barbearias.

API construída com **FastAPI**, utilizando arquitetura em camadas (routes, services, repositories, models).


## 🚀 Tecnologias utilizadas

- Python 3.14
- FastAPI
- Uvicorn
- Pydantic
- SQLAlchemy (estrutura preparada)
- Git

## ⚙️ Como rodar o projeto

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/SEU-USUARIO/goiabarber.git
cd goiabarber
```

### 2️⃣ Criar ambiente virtual

```bash
python -m venv venv
```

### 3️⃣ Ativar ambiente virtual

Windows:
```bash
venv\Scripts\activate
```

Mac/Linux:
```bash
source venv/bin/activate
```

### 4️⃣ Instalar dependências

```bash
pip install fastapi uvicorn
```

### 5️⃣ Rodar o servidor

```bash
uvicorn app.main:app --reload
```

---

