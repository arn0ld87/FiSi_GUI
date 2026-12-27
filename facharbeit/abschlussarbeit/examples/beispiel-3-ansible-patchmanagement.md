# Beispiel 3: Automatisiertes Patchmanagement für Linux-Server mit Ansible

> **FIKTIVES LERNBEISPIEL.** Betrieb, Personen, Zahlen und Ergebnisse sind erfunden und dienen nur dazu, Aufbau, Tiefe und Begründungsstil zu zeigen. Nicht als eigene Projektinhalte übernehmen. Versionen sind Beispielwerte.

**Themenfeld:** Automatisierung, Linux-Administration, Patchmanagement · **Art:** B (IHK-Projekt) – Variante auch als D (Lernfeldarbeit) denkbar

## Steckbrief

| Feld | Inhalt |
|---|---|
| Ausgangslage | 12 Debian-/Ubuntu-Server (Web, Datenbank, Monitoring). Updates manuell per SSH, Reihenfolge nach Gefühl, kein Nachweis, wann welcher Server gepatcht wurde |
| Problem | Ø 8 h/Monat Aufwand; 3 Server waren laut `apt` > 60 Tage ohne Sicherheitsupdates (Bestandsaufnahme, Anlage A1) |
| Ziel | Wöchentliche Sicherheitsupdates für alle Server per Playbook, gestaffelt (Test → Produktion), Bericht je Lauf, Aufwand ≤ 2 h/Monat |
| Abgrenzung | Kein Distributions-Upgrade, keine Windows-Server, keine Einführung von AWX/Tower |

## Entscheidung (Kurzfassung)

Alternativen: (1) `unattended-upgrades` auf jedem Server, (2) Ansible-Playbook mit Staging, (3) kommerzielles Patch-Tool. Kriterien: Kontrolle der Reihenfolge (DB-Server zuletzt, Neustart koordiniert), Nachweisbarkeit, Kosten, Know-how im Team. (1) scheidet beim Muss-Kriterium „koordinierter Neustart“ aus; (3) zu teuer für 12 Server. Ehrlicher Hinweis in der Doku: `unattended-upgrades` bleibt für reine Sicherheitsupdates eine sinnvolle Ergänzung.

## Auszug Umsetzung

```yaml
# patch.yml – getestet mit ansible-core 2.16 auf Debian 12 / Ubuntu 24.04 (Beispielversionen)
- name: Sicherheitsupdates einspielen
  hosts: "{{ zielgruppe }}"     # staging oder produktion
  serial: 1                     # ein Server nach dem anderen
  become: true
  tasks:
    - name: Paketquellen aktualisieren und Upgrades einspielen
      ansible.builtin.apt:
        update_cache: true
        upgrade: safe
      register: upd

    - name: Prüfen, ob Neustart nötig ist
      ansible.builtin.stat:
        path: /var/run/reboot-required
      register: rb

    - name: Neustart, falls erforderlich
      ansible.builtin.reboot:
        reboot_timeout: 600
      when: rb.stat.exists
```

Dokumentierte Begründungen: `serial: 1` wegen Lastverteilung; `upgrade: safe` statt `dist` (keine Paketentfernungen); Test vorab mit `--check --diff` auf Staging. Sicherheitsfolge: Das Ansible-Konto braucht sudo – beschränkt auf einen dedizierten Benutzer mit SSH-Schlüssel, Schlüssel nur auf dem Steuerknoten.

## Auszug Wirtschaftlichkeit

Tabelle 1: Projektkosten

| Posten | Rechnung | Betrag |
|---|---|---|
| Prüfling | 40 h × 15,00 € | 600,00 € |
| Mitarbeitende (Review, Abnahme) | 3 h × 55,00 € | 165,00 € |
| **Summe** | | **765,00 €** |

Einsparung: (8 h − 2 h) × 55 € = 330 €/Monat. Amortisation: 765 € / 330 € ≈ 2,3 Monate.

## Auszug Tests

| Test-ID | Anforderung | Erwartet | Nachweis |
|---|---|---|---|
| T01 | Idempotenz | Zweiter Lauf direkt danach meldet `changed=0` | Ausgabe Anlage A5 |
| T03 | Koordinierter Neustart | Nur Server mit `/var/run/reboot-required` starten neu, nacheinander | Log Anlage A5 |
| T06 | Fehlerfall | Nicht erreichbarer Host bricht den Lauf für andere nicht ab, erscheint im Bericht | Abb. 6 |

## Was dieses Beispiel zeigt

- Code nur als kurzer, kommentierter Auszug mit Version und Begründung; das komplette Playbook in die Anlage (Obergrenze: Vorgabe der eigenen Kammer).
- Sicherheitsfolgen (sudo, Schlüssel) werden offen benannt.
- Mögliche Nachfragen (Übungsfragen, keine echten Prüfungsfragen): Was bedeutet Idempotenz? Unterschied `upgrade: safe`/`dist`? Wie verhindern Sie, dass ein fehlerhaftes Update alle Server lahmlegt? Wo liegen Secrets (Ansible Vault)?
