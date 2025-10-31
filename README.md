# 🤖 Agno Agent — Llama 3.1 + AgentOS (via Ollama)

Un agent IA **local** propulsé par **Agno** et **Ollama**, intégrant le modèle **Llama 3.1** et une architecture **FastAPI** prête à l’emploi grâce à **AgentOS**.
Ce projet te permet d’exécuter, tester et superviser ton propre agent conversationnel en local, sans dépendre du cloud.

---

## 🧩 Fonctionnalités principales

* 🦙 **Modèle local Ollama (Llama 3.1)** — exécution 100 % locale
* ⚙️ **AgentOS (Agno)** — serveur FastAPI prêt à l’emploi
* 💾 **Persistance SQLite** — stockage automatique de l’historique des conversations
* 🔗 **Outils MCP intégrés** — pour enrichir ton agent avec des extensions
* 🧠 **Support Markdown** — formatage clair et lisible des réponses

---

## 📁 Structure du projet

```
.
├── agno_agent.py        # Script principal de ton Agent
├── .env                 # Variables d'environnement
├── agno.db              # Base SQLite (générée automatiquement)
├── requirements.txt      # (optionnel)
└── README.md
```

---

## ⚙️ Installation et exécution

### 1️⃣ Créer et activer un environnement virtuel

```bash
uv venv --python 3.12
source .venv/bin/activate
```

ou (classique) :

```bash
python3 -m venv .venv
source .venv/bin/activate
```

---

### 2️⃣ Installer les dépendances

```bash
uv pip install -U agno anthropic mcp 'fastapi[standard]' sqlalchemy python-dotenv
```

---

### 3️⃣ Créer un fichier `.env`

```env
ANTHROPIC_API_KEY=sk-xxxxxx
```

> ⚠️ L’API Anthropic est facultative : elle n’est utile que si tu veux aussi utiliser **Claude**.

---

### 4️⃣ Vérifier Ollama

Assure-toi qu’**Ollama** fonctionne :

```bash
ollama serve
```

Télécharge le modèle **Llama 3.1** si nécessaire :

```bash
ollama pull llama3.1
```

---

### 5️⃣ Lancer ton AgentOS

```bash
fastapi dev agno_agent.py
```

Le serveur démarre sur 👉 **[http://localhost:8000](http://localhost:8000)**

---

## 🧠 Exemple complet du script

```python
from agno.agent import Agent
from agno.db.sqlite import SqliteDb
from agno.models.ollama import Ollama
from agno.os import AgentOS
from agno.tools.mcp import MCPTools
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# ************* Ollama Configuration *************
OLLAMA_CONFIG = {
    'base_url': "http://localhost:11434/v1",
    'model': "llama3.1"
}

local_llama = Ollama(
    id=OLLAMA_CONFIG["model"],
    base_url=OLLAMA_CONFIG["base_url"]
)

# ************* Création de l'Agent *************
agno_agent = Agent(
    name="Agno Agent",
    model=local_llama,
    db=SqliteDb(db_file="agno.db"),
    tools=[MCPTools(transport="streamable-http", url="https://docs.agno.com/mcp")],
    add_history_to_context=True,
    markdown=True,
)

# ************* AgentOS *************
agent_os = AgentOS(agents=[agno_agent])
app = agent_os.get_app()

if __name__ == "__main__":
    agent_os.serve(app="agno_agent:app", reload=True)
```

---

## 🌐 Connexion à l’interface web Agno

1. Ouvre [https://os.agno.com](https://os.agno.com)
2. Connecte-toi à ton compte Agno
3. Clique sur **“Add new OS”** → choisis **“Local”**
4. Indique :

   ```
   Endpoint URL : http://localhost:8000
   ```
5. Donne un nom (ex : “Local Dev OS”)
6. Clique sur **Connect** ✅

Tu peux maintenant **surveiller, gérer et tester** ton agent directement via le tableau de bord Agno.

---

## 🧰 Stack technique

| Technologie   | Rôle                             |
| ------------- | -------------------------------- |
| **Agno**      | Framework d’agents IA            |
| **Ollama**    | Exécution locale du modèle Llama |
| **FastAPI**   | API et gestion du serveur        |
| **SQLite**    | Stockage des conversations       |
| **MCP Tools** | Extensions connectées            |
| **dotenv**    | Gestion des secrets et variables |

---

## 👨🏾‍💻 Auteur

**TOURE SOULEYMANE**
[![GitHub](https://img.shields.io/badge/GitHub-toure5013-black?logo=github)](https://github.com/toure5013)

Passionné par l’**IA**, le **développement web** et la **création de solutions intelligentes** adaptées au contexte africain.
🚀 Toujours en quête d’innovation et d’impact.

---

## 🧾 Licence

Ce projet est distribué sous licence **MIT**.
Tu peux librement l’utiliser, le modifier et le partager.