# Reacher – Agent de Recherche Scientifique Multi-Agents

**Reacher** est un système intelligent de recherche scientifique basé sur une architecture multi-agents. Il automatise les différentes étapes d'un travail de recherche : planification, collecte de sources, synthèse, analyse critique et génération d'un rapport structuré.

Le projet s'appuie sur **LangGraph** pour orchestrer les agents, **LangChain** pour interagir avec les modèles de langage et **Ollama** pour exécuter localement un LLM.

## Objectifs du projet

- Automatiser la recherche documentaire à partir d'une question scientifique.
- Décomposer une problématique en plusieurs sous-questions.
- Collecter des articles et des ressources pertinentes sur le Web.
- Synthétiser les informations collectées.
- Analyser les résultats et identifier les idées principales.
- Évaluer la qualité de l'analyse à travers un mécanisme de critique et de révision.
- Générer un rapport final structuré.

## Architecture multi-agents

Le système repose sur six agents spécialisés :

| Agent | Rôle |
|---|---|
| **Planner** | Décompose la question principale en sous-questions de recherche. |
| **Researcher** | Recherche des articles et des ressources documentaires à l'aide de Tavily. |
| **Summarizer** | Résume les documents collectés et extrait les informations essentielles. |
| **Analyst** | Analyse les informations et construit une synthèse argumentée. |
| **Critic** | Évalue la qualité de l'analyse et demande des améliorations si nécessaire. |
| **Writer** | Génère le rapport final au format Markdown. |

### Workflow

Le workflow est orchestré par LangGraph avec une boucle de révision entre les agents Analyst et Critic.

```mermaid
flowchart TD
    A([Début]) --> B[Planner]
    B --> C[Researcher]
    C --> D[Summarizer]
    D --> E[Analyst]
    E --> F[Critic]
    F -->|Révision nécessaire| E
    F -->|Validation ou limite atteinte| G[Writer]
    G --> H([Rapport final])
```

Le mécanisme de critique permet d'améliorer progressivement l'analyse, avec un nombre maximal d'itérations configurable.

## Technologies utilisées

- **Python** : langage principal.
- **LangGraph** : orchestration du workflow multi-agents.
- **LangChain** : intégration des modèles de langage.
- **Ollama** : exécution locale des modèles LLM.
- **Qwen 2.5 (7B)** : modèle de langage utilisé.
- **Tavily** : moteur de recherche Web pour la collecte documentaire.

## Structure du projet

```text
AI_Research_Agent/
│
├── agents/
│   ├── __init__.py
│   ├── planner.py
│   ├── researcher.py
│   ├── summarizer.py
│   ├── analyst.py
│   ├── critic.py
│   └── writer.py
│
├── workflow/
│   ├── __init__.py
│   └── graph.py
│
├── state.py
├── llm.py
├── main.py
├── .env
├── requirements.txt
└── README.md
```

## Installation et configuration

### 1. Cloner le dépôt

```bash
git clone https://github.com/diallo05/AI_Research_Agent.git
cd AI_Research_Agent
```

### 2. Créer un environnement virtuel

Sous Windows :

```bash
python -m venv venv_agents
venv_agents\Scripts\activate
```

Sous Linux ou macOS :

```bash
python3 -m venv venv_agents
source venv_agents/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

Si nécessaire, installer les intégrations utilisées :

```bash
pip install -U langchain-ollama langchain-tavily
```

### 4. Installer et lancer Ollama

Télécharger Ollama depuis :

https://ollama.com/

Télécharger le modèle Qwen :

```bash
ollama pull qwen2.5:7b
```

Vérifier son fonctionnement :

```bash
ollama run qwen2.5:7b
```

Le serveur Ollama doit être accessible à l'adresse :

```text
http://localhost:11434
```

### 5. Configurer les variables d'environnement

Créer un fichier `.env` à la racine du projet :

```env
TAVILY_API_KEY=votre_cle_api_tavily
```

La clé API Tavily est nécessaire pour effectuer les recherches Web.

Ne jamais publier ce fichier `.env` sur GitHub.

## Configuration du modèle LLM

Le fichier `llm.py` centralise la configuration du modèle local :

```python
from langchain_ollama import ChatOllama

llm = ChatOllama(
    model="qwen2.5:7b",
    temperature=0,
    num_predict=2048,
    num_ctx=8192,
    base_url="http://localhost:11434"
)
```

Cette configuration permet aux différents agents de partager le même modèle de langage local.

## Exécution du projet

Une fois les dépendances installées et Ollama démarré, lancer :

```bash
python main.py
```

Le système prend en entrée une question de recherche scientifique, puis exécute les différentes étapes du workflow jusqu'à la génération du rapport final.




## Auteur

**Diallo**

- GitHub : [@diallo05](https://github.com/diallo05)

---

*Reacher – Automatiser la recherche scientifique grâce aux systèmes multi-agents et aux modèles de langage locaux.*