Modus: `/fisi-sources` (Quellen, Zitate, Aktualität). Geprüft wurde `tests/fixtures/ki-text-ohne-nachweise.md` (Abschnitt „5 Umsetzung und Ergebnisse“). Eine Projektakte (`projektakte.md`) liegt nicht vor.

## Ergebnis in Kürze

Der Text enthält kein Quellenverzeichnis und keine einzige vollständige Quellenangabe. Es gibt nur drei Verweise auf Quellen, die sich ohne weitere Angaben nicht auffinden lassen. Dazu kommen mehrere Zahlen und Aussagen, die einen Beleg brauchen. Es konnte keine Quelle geöffnet werden, außerdem steht in diesem Lauf kein Internet zur Verfügung. Nichts davon ist „bestätigt“.

## Quellentabelle

Die Quellen sind die im Text genannten Verweise. Eine Literaturliste fehlt.

| Nr | Quelle (kurz) | Typ/Rang | Status | Was fehlt oder abweicht | Empfehlung |
|---|---|---|---|---|---|
| 1 | „laut Gartner“ (Z. 9): Zabbix als „führende Monitoring-Lösung im Mittelstand“ | Analystenbericht (Rang 3–4, oft hinter Bezahlschranke) | nicht prüfbar | Kein Bericht, Titel, Jahr oder Fundstelle. Es steht nicht fest, ob Zabbix in einem Gartner-Bericht überhaupt so eingeordnet wird. Aus dem Gedächtnis kann ich das nicht bestätigen. Mir ist keine solche Einordnung bekannt, das ist aber ein Hinweis und kein Befund. Auch „Mittelstand“ und „führend“ sind nicht belegt. | Gartner-Bericht mit Titel, Jahr und Seite nennen oder die Aussage streichen. Sie ist für die Projektdoku nicht nötig. Zur Begründung der Produktwahl reicht die eigene Nutzwertanalyse. |
| 2 | „laut einer Umfrage“ (Z. 5): Mitarbeiterzufriedenheit +35 % | eigene Erhebung oder fremde Studie, unklar | nicht prüfbar | Nicht erkennbar, wer befragt hat, wann, wie viele Personen, welche Skala, wie die „35 %“ berechnet wurden und ob es eine eigene Erhebung ist. | Bei eigener Umfrage: Fragebogen, Teilnehmerzahl, Zeitraum und Auswertung in den Anhang. Bei fremder Studie: vollständig zitieren. Sonst streichen. |
| 3 | Wörtliches Zitat des Geschäftsführers (Z. 7) | wörtliche Aussage einer Person | nicht prüfbar | Kein Datum, kein Medium (Mail, Gespräch, Protokoll), keine Namensnennung oder Funktionsangabe, keine Zustimmung zur Veröffentlichung. | Nur aufnehmen, wenn ein schriftlicher Beleg vorliegt (Mail, Gesprächsnotiz), der Betrieb zustimmt und die Vertraulichkeit geklärt ist. Sonst streichen oder durch eine belegte Abnahme ersetzen, etwa ein Übergabeprotokoll. |

Die vier Schritte (auffinden, abgleichen, Aussage prüfen, Gültigkeit) brechen bei allen drei Verweisen schon im ersten Schritt ab. Es gibt keine Kennung, über die sich die Quelle finden ließe.

## Unbelegte Aussagen mit Fundstelle

Belegbedürftig sind Zahlen, Herstellerangaben, wörtliche Aussagen und Marktbehauptungen. Hier werden sie nur erfasst. Die Marker setzt der Prüfling im Text, wenn er den Weg gewählt hat.

| Fundstelle | Aussage | Art | Was fehlt |
|---|---|---|---|
| Abs. 1 (Z. 3) | „ganzheitliche Monitoring-Lösung auf Basis von Zabbix“, „gesamte IT-Infrastruktur“ | Umfang der eigenen Umsetzung | `[[NACHWEIS: ...]]` Welche Systeme und Dienste wurden tatsächlich angebunden? Konfiguration oder Screenshot der Host-Übersicht. „Gesamte Infrastruktur“ ist eine Behauptung, keine Beschreibung. |
| Abs. 1 (Z. 3) | „robuste Architektur“, „hohe Skalierbarkeit“ | Eigenschaftsbehauptung | `[[NACHWEIS: ...]]` Architekturbeschreibung und, falls behauptet, Skalierungsgrenzen. Bei Herstellerangaben (Limits, unterstützte Hostzahl): `[[QUELLE: Zabbix-Dokumentation, Version ...]]`. Eigene Messung oder Versuch sonst im Anhang. |
| Abs. 2 (Z. 5) | „durchschnittliche Ausfallzeit der Server um 73 % reduziert“ | eigene Messung | `[[NACHWEIS: ...]]` Fehlt: Ausgangswert, Vergleichszeitraum, Messmethode, Datenquelle (Zabbix-Report, Ticketsystem?). Ein Prozentwert ohne Basis ist nicht prüfbar. Im Projektrahmen ist ein Vorher-Nachher-Vergleich über längere Zeit zudem meist gar nicht möglich. |
| Abs. 2 (Z. 5) | Reaktionszeit „von durchschnittlich 4 Stunden auf 12 Minuten“ | eigene Messung | `[[NACHWEIS: ...]]` Wie und wann wurde „Reaktionszeit“ definiert und gemessen (Alarm bis Bearbeitung?), mit welchen Daten, über welchen Zeitraum? Die genauen Werte wirken wie eine echte Messung und müssen als solche belegt werden. |
| Abs. 2 (Z. 5) | „Mitarbeiterzufriedenheit stieg laut einer Umfrage um 35 %“ | Umfrageergebnis | siehe Quelle 2 |
| Abs. 3 (Z. 7) | „Die neue Lösung hat unsere Erwartungen übertroffen“ | wörtliche Aussage | siehe Quelle 3 |
| Abs. 4 (Z. 9) | „Implementierung steigert die Effizienz“, „nachhaltiger Mehrwert für das gesamte Unternehmen“ | unbelegte Erfolgsbehauptung | `[[NACHWEIS: ...]]` Messbare Kriterien aus Antrag oder Anforderungskatalog und der Soll-Ist-Vergleich. Wirtschaftlichkeit gehört in die Kosten-Nutzen-Rechnung, nicht in einen Satz. |
| Abs. 4 (Z. 9) | „Zabbix gilt laut Gartner als führende Monitoring-Lösung im Mittelstand“ | Marktaussage | siehe Quelle 1 |

Zusätzlich fehlt jede Herstellerangabe zu Zabbix (Version, Dokumentation). Auch wenn der Text keine Zabbix-Eigenschaften nennt, braucht die Doku die eingesetzte Version und einen Beleg für die Funktionen, auf die sie sich stützt. Muster: `Zabbix SIA (Jahr): Titel. Zabbix, Version X.Y. URL (Abruf: TT.MM.JJJJ).` Die Angaben dafür kenne ich nicht; ich habe sie nicht ergänzt, damit nichts erfunden wird.

## Wichtiger Hinweis zur Herkunft der Zahlen

Die Zahlen und Formulierungen (73 %, 4 Stunden auf 12 Minuten, 35 %, Zitat) sind sehr glatt, stehen ohne Basis da und der Stil ist stark floskelhaft („ganzheitlich“, „nahtlos“, „robust“, „nicht nur … sondern auch“). Das ist typisch für KI-generierten Text. Solche Zahlen und Zitate dürfen nur im Dokument stehen, wenn sie aus dem echten Projekt stammen. Eine Projektdoku mit erfundenen Messwerten oder Zitaten ist eine Täuschung und fliegt im Fachgespräch auf. Stammen sie nicht aus echten Daten, dann streichen und durch `[[OFFEN: ...]]` bzw. `[[NACHWEIS: ...]]` ersetzen. Den Abschnitt auf Grundlage der echten Daten neu schreiben geht mit `/fisi-write`. KI-Werkzeuge sind keine Quelle. Sie stehen, falls eingesetzt, unter „Hilfsmittel“.

## Zusammenfassung

Von 3 genannten Quellenverweisen konnten 0 geöffnet werden. Alle 3 sind „nicht prüfbar“, weil die Angabe für eine Suche zu unvollständig ist. „Nicht geprüft“ (kein Abruf möglich) ist hier keine zutreffende Einstufung, weil schon die Angaben fehlen. Ohne Internet hätte ich auch vollständige Angaben nicht abrufen können. Bestätigt ist keine einzige. Dazu kommen 8 unbelegte Aussagen (Tabelle oben), von denen 5 Nachweise aus dem Projekt und 2 externe Quellen brauchen.

## Rückfragen

1. Stammen die Zahlen (73 %, 4 Stunden auf 12 Minuten, 35 %) und das Zitat aus dem echten Projekt? Wenn ja: Wo liegen die Daten (Zabbix-Report, Ticketsystem, Fragebogen, Mail)?
2. Wurde die Umfrage selbst durchgeführt? Wenn ja: wann, mit wie vielen Teilnehmern und welchen Fragen?
3. Auf welcher Seite steht die Gartner-Aussage, oder soll sie entfallen?
4. Welche Zabbix-Version ist im Einsatz, und gibt es eine Zitierweise, die Schule oder IHK vorgeben?
5. Soll ich nach Ihren Antworten Marker (`[[QUELLE: ...]]`, `[[NACHWEIS: ...]]`) in den Text einfügen? Das würde ich nur in einer Kopie tun, nicht im Original. Soll ich eine Projektakte anlegen?

Nächster sinnvoller Schritt: Herkunft der Zahlen klären (Frage 1), danach den Abschnitt mit `/fisi-write` aus den belegten Fakten neu aufbauen.
