
# Roadmap for ‘Financial Data Platform’ Final Release e Organization

A multi-language software delivery project designed to process, aggregate, and validate financial transactions.

## Project Purpose

A financial institution receives daily transaction data (CSV). Before routing this data to downstream reporting systems, it must be aggregated by a high-performance C++ engine and validated by a robust Python service.

### Repository Structure

* `cpp-engine/`: C++17 engine that aggregates CSV data into JSON metrics.
* `python-validator/`: Python service that enforces business rules on the JSON output.
* `data/`: Sample input files.
* `docs/`: Architecture diagrams and team planning templates.
* `.github/workflows/`: CI/CD automation.

---

#### What needs to be completed?

##### C++ Engine

* TransactionProcessor.cpp: implements other business logic rules.
* Test_processor.cpp: need to implement 4 GoogleTest suite in c++.
* CmakeList.txt: enable compiler warning

##### Python Validator

validate.py: contains a simple json.load() to check if the output report.json file is correctly formatted. Need to add constraints (3) in the validate_report method.
test_validate.py: implement 4 test for validating the final produces report.json using pytest library.

---

#### Team e Repository Organization

Project Manager: defines roadmap.
DevOps Engineer: defines ci/cd pipeline and infrastructure.
C++ Devs: adjust business logic rules and implements the missing 4 GoogleTest.
Python Devs: add missing constraints in the validate method and implements 4 test with pytest library.

#### Github Repository

<https://github.com/Formola/Lab-CICD-Pipeline-githubactions>

Project Manager creates a principal repository and invites the team members.
Rules: keep main branch clean. To implements missing TODOs, everyone should create a separate git branch to implements the feature. After a team review, that feature can be merged inthe main branch (useful for probably later pipeline github action!). Best practice suggests to open Pull Request for merging in main.

---

##### C++ Devs: Paolo e Matteo

adjust business logic rules and implements the missing 4 GoogleTest.

* TransactionProcess.h: adjust Report struct to extend business logic.
* TransactionProcessor.cpp: implements other business logic rules.
* Test_processor.cpp: need to implement 4 GoogleTest suite in c++.
* CmakeList.txt: enable compiler warning

##### Working Branches for c++

business_logic_c++
C++Test

---

##### Python Devs: Maria Pia e Massimo

add missing constraints in the validate method and implements 4 test with pytest library.

validate.py: contains a simple json.load() to check if the output report.json file is correctly formatted. Need to add constraints (3) in the validate_report method.
test_validate.py: implement 4 test for validating the final produces report.json using pytest library.

##### Working Branches for python

python-validator-tests
python_tests_validate

---

#### DevOps Engineer: Paolo

Pipeline Github Actions.

La pipeline consiste in un workflow di build e testing per entrambi gli ambienti c++ e python.
Si attiva ogni volta che viene eseguito un push su un branch secondario (tutti tranne main). Il suo compito è scaricare il codice su un server temporaneo per compilarlo e testarlo in totale isolamento.
Prima verifica il codice C++ eseguendo test unitari, poi configura l'ambiente Python per testare il validatore.
Successivamente, esegue un test di integrazione simulando il lavoro reale: fa elaborare un file CSV al C++ e fa controllare il risultato JSON a Python. Se tutto funziona senza intoppi, la pipeline diventa verde, confermando che le modifiche sono sicure e pronte per essere unite al branch principale.

Quando gli step sono tutti completati con successo, si può procedere con la PR. Dopo la review in team si fa il merge in main.

![alt text](image.png)

#### Results

![alt text](image-1.png)

![alt text](image-2.png)

![alt text](image-3.png)
