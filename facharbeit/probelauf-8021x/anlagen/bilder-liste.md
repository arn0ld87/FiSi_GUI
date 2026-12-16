# Bilder für die Probelauf-Dokumentation

Alle Bilder dieser Liste sind für den Probelauf erzeugt und zeigen kein echtes System. In der Dokumentation steht deshalb in jeder Bildunterschrift „Illustration, KI-erzeugt, kein Nachweis“. Format PNG, Querformat, etwa 1600 × 1000 px, heller Hintergrund, Dateien in diesen Ordner legen.

| Datei | Kapitel | Was zu sehen sein soll |
|---|---|---|
| `abb1-netzplan.jpeg` | 4.3 | Netzplan zweier Standorte. Zentrum: DC01 (AD DS, NPS sekundär), CA01 (AD CS), Core-Switch, Firewall Sophos XGS. Plagwitz: DC02 (NPS primär), 5 Access-Switches Aruba 2930F, VLAN 10 Büro, 20 Drucker, 30 Telefonie, 40 Gäste. IPsec-Tunnel zwischen den Standorten. Ersetzt die Zeichnung `netzplan-plagwitz.svg`. |
| `abb2-anmeldeablauf.jpeg` | 4.3 | Ablaufdiagramm: Gerät steckt an Port → Switch fragt Identität (EAPOL) → RADIUS an NPS → Zertifikat gültig: VLAN 10; kein 802.1X: MAB → MAC bekannt: VLAN 20 oder 30; sonst VLAN 40. |
| `abb3-nps-richtlinie.jpeg` | 5.2 | Windows-Server-Konsole „Netzwerkrichtlinienserver“, Netzwerkrichtlinie „LAN-EAP-TLS-Büro“, Bedingung Gruppe Domänencomputer, Einstellungen Tunnel-Type VLAN, Tunnel-Medium-Type 802, Tunnel-Pvt-Group-ID 10. |
| `abb4-zertifikatvorlage.jpeg` | 5.1 | Zertifizierungsstellen-Konsole, Vorlage „Kanzlei-Computer-802.1X“, Reiter Sicherheit: Domänencomputer mit Registrieren und Automatisch registrieren. |
| `abb5-gpo-kabelnetz.jpeg` | 5.3 | Gruppenrichtlinien-Editor, Richtlinie für Kabelnetzwerke (IEEE 802.3): Smartcard oder anderes Zertifikat, Authentifizierungsmodus Computerauthentifizierung. |
| `abb6-switch-port.jpeg` | 5.4 | Terminalfenster mit der Portkonfiguration eines Aruba 2930F: `aaa port-access authenticator`, `mac-based`, Gäste-VLAN 40 (unauth-vid). |
| `abb7-ereignis-6273.jpeg` | 6.2 | Windows-Ereignisanzeige, Ereignis 6273 „Der Netzwerkrichtlinienserver hat einem Benutzer den Zugriff verweigert“, Calling-Station-ID eines Telefons. |
| `abb8-test-gaeste-vlan.jpeg` | 6.2 | Eingabeaufforderung eines Fremdgeräts in VLAN 40: Ping auf Dateiserver schlägt fehl, Ping ins Internet gelingt. |
