# Gegenprobe: Was würden Sie beanstanden?

Ein Lernprogramm für angehende Fachinformatiker prüft Projektanträge und Dokumentationen. Dieser Bogen soll zeigen, wo es mit dem Urteil eines erfahrenen Prüfers übereinstimmt und wo nicht.

- Beide Texte sind **erfunden** und absichtlich fehlerhaft. Die Dokumentation ist gekürzt.
- Bitte je Aussage **ein** Kreuz setzen. Es gibt keine richtige Antwort.
- Bitte nichts aus echten Prüfungen eintragen: keine Fragen, keine Fälle, keine Namen.
- Dauer: etwa zehn Minuten.

## Teil 1: Projektantrag

### Projektantrag

**Projektbezeichnung:** Installation von Windows 11 auf 25 Rechnern

**Kurzbeschreibung:** Die Rechner in der Firma sind veraltet. Ich installiere Windows 11 auf 25 neuen Rechnern und richte sie ein.

**Ist-Zustand:** Die alten Rechner laufen mit Windows 10 und sind langsam.

**Ziel:** Alle Mitarbeiter haben neue Rechner mit Windows 11.

**Zeitplanung:**

| Phase | Stunden |
|---|---|
| Planung | 2 |
| Installation der 25 Rechner | 30 |
| Test | 1 |
| Dokumentation | 4 |
| **Summe** | **40** |

### Ihre Einschätzung zum Antrag

| Nr. | Aussage | würde ich beanstanden | würde ich nicht beanstanden | entscheidet jeder Ausschuss anders |
|:--|:----------------------|:------:|:------:|:------:|
| 1 | Im Zeitplan fehlen Konzept oder Entscheidung und die Übergabe. | ☐ | ☐ | ☐ |
| 2 | Die Phasen ergeben 37 Stunden, angegeben sind 40. | ☐ | ☐ | ☐ |
| 3 | Das Projekt ist eine reine Installation ohne eigene fachliche Entscheidung. | ☐ | ☐ | ☐ |
| 4 | Eine Wirtschaftlichkeitsbetrachtung ist nicht angekündigt. | ☐ | ☐ | ☐ |
| 5 | Eine Stunde Test für 25 Rechner ist zu knapp. | ☐ | ☐ | ☐ |

## Teil 2: Projektdokumentation (Auszug)

### 1 Einleitung

#### 1.1 Projektumfeld

Der Ausbildungsbetrieb ist ein Großhändler mit 60 Mitarbeitenden an einem Standort. Das WLAN wurde bisher mit einem gemeinsamen WPA2-Schlüssel (PSK) betrieben, der seit 2021 nicht geändert wurde, weil dafür alle 48 Geräte neu eingerichtet werden müssten.

#### 1.2 Projektziel

Ziel war, die WLAN-Anmeldung auf WPA2/WPA3-Enterprise mit persönlicher Anmeldung über Active Directory umzustellen, sodass ausgeschiedene Mitarbeitende durch Deaktivieren ihres AD-Kontos keinen WLAN-Zugang mehr haben.

##### 1.2.1 Messbare Kriterien

Anmeldung mit AD-Konto auf Windows, Android und iOS; deaktiviertes Konto wird abgewiesen; Umstellung ohne Ausfall außerhalb eines Wartungsfensters.

### 2 Projektplanung

| Phase | geplant (h) |
|---|---|
| Analyse | 5 |
| Entwurf | 7 |
| Umsetzung | 13 |
| Test | 5 |
| Übergabe | 3 |
| Dokumentation | 6 |
| **Summe** | **39** |

### 4 Entwurf

#### 4.1 Alternativen

Ich habe den Windows-Dienst NPS (Netzwerkrichtlinienserver) auf einem vorhandenen Member-Server mit FreeRADIUS auf einer neuen Debian-VM verglichen. NPS war bereits lizenziert und das Team kennt Windows-Server-Rollen; FreeRADIUS hätte eine zusätzliche Anbindung an AD über Samba/winbind erfordert.

*[Bild: Netzplan WLAN-Authentifizierung, ohne Nummer und Beschriftung]*

Wie in Abb. 2 zu sehen, kommunizieren die Access Points über UDP 1812 mit dem NPS.

#### 4.2 Entscheidung

| Kriterium | Gewicht | NPS | FreeRADIUS |
|---|---|---|---|
| Integration AD | 40 % | 9 | 6 |
| Know-how im Team | 30 % | 8 | 4 |
| Kosten | 20 % | 8 | 8 |
| Flexibilität | 10 % | 5 | 9 |
| **Nutzwert** | 100 % | **8,1** | **5,9** |

### 5 Umsetzung

Ich habe auf dem NPS ein Serverzertifikat aus der internen Zertifizierungsstelle eingebunden, damit die Clients bei PEAP-MSCHAPv2 den Server prüfen können. Für die Android- und iOS-Geräte habe ich das Stammzertifikat per MDM verteilt [Screenshot MDM-Profil].

### 6 Test

Ein deaktiviertes Testkonto wurde abgewiesen (Ereignis-ID 6273 im NPS-Log, siehe Anlage).

### 8 Fazit

Das Projekt wurde mit 41 statt 39 Stunden abgeschlossen; die Mehrzeit entstand durch die Zertifikatsverteilung auf iOS.

### Ihre Einschätzung zur Dokumentation

| Nr. | Aussage | würde ich beanstanden | würde ich nicht beanstanden | entscheidet jeder Ausschuss anders |
|:--|:----------------------|:------:|:------:|:------:|
| 6 | Gebraucht wurden 41 Stunden, erlaubt sind höchstens 40. | ☐ | ☐ | ☐ |
| 7 | Der Nutzwert für FreeRADIUS ist falsch: Es sind 6,1 statt 5,9. | ☐ | ☐ | ☐ |
| 8 | Die Dokumentation enthält keine Wirtschaftlichkeitsbetrachtung. | ☐ | ☐ | ☐ |
| 9 | Es steht nicht da, ob die Endgeräte das Serverzertifikat wirklich prüfen müssen. | ☐ | ☐ | ☐ |
| 10 | Der Netzplan hat keine Nummer, der Text verweist trotzdem auf „Abb. 2“. | ☐ | ☐ | ☐ |

## Zum Schluss

Welcher Mangel fehlt in den beiden Listen? Was hätten Sie zuerst angesprochen?

&nbsp;

&nbsp;
