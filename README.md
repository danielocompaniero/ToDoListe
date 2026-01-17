# To Do Liste

Autor Daniel

## Vorgehensweise:

### Schritt 1. Installationen:

Mit dem folgenden Befehl, wird eine isolierte virtuelle Umgebung für das Python Projekt erstellt. Dieser ermöglicht Isolation von andren Projekten, das System bleibt sauber:

``python -m venv venv``

Damit aktiviert man dann diese Umgebung:

``venv\Scripts\activate``

Darauffoglend installieren wir flask:
``pip install flask``

Der jetzt folgende Befehl installiert wichtige Pakete für das Backend. 
`pip install flask-sqlalchemy flask-cors psycopg2-binary`

* **flask-sqlalchemy** :
  Dieser ermöglicht es das die Datenbank übre Python Klassen statt SQL Befehle arbeiten kann. Object Relational Mapper (ORM)

* **flask-cors:**
  Erlaubt, dass das Forntend (BSP Port 8080) mit dem Backend (BSP Port 5000) kommunizieren kann.
  
  Ohne CORS würde der Browser Fetch-Anfragen vom Frontend zum Backend blockieren. Da werden die Cross-Origin-Requests erlaubt. Erluabt das die Cotnainer miteinander koommunizieren.

* **psycopg2-binary:** 
  
  Verbindet Python mit PostgreSQL datenbanken. SQLalchemy braucht diesen Treiber um mit einer Postgres Db zu kommunizieren.





## Testen:

### Curl Tests:

**POST**

Man fügt ein Test Objekt rein, welches als default mit einem Falschen Wert gesetzt wurde. (Ist in der DB ersichtilch)

```
curl -X POST http://localhost:5000/api/tasks -H "Content-Type: application/json" -d "{\"title\": \"Hausaufgaben machen\"}"
```

**Get**

Bekommt das Objekt zurück:

```
curl -X GET http://localhost:5000/api/tasks
```

**PUT**

Verändert auf nciht erledigt auf erledigt:

```
curl -X PUT http://localhost:5000/api/tasks/1/
```

**DELETE**

Entweder man löscht ein Objekt oder alle:

```
curl -X DELETE http://localhost:5000/api/tasks/1
```

```
curl -X DELETE http://localhost:5000/api/tasks/
```



## TODO:

- [ ] Frontend erstellen und mit backend verbinden

- [ ] Dokumentation erweitern

- [ ] Neue Tabellen hinzufügen (USER)

- [ ] CI/CD + Testcases




