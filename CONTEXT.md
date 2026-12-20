# FiSi GUI

Begriffe, die in Oberfläche, Code, Issues und Dokumentation dasselbe bedeuten sollen. Nur ein Glossar, keine Beschreibung der Umsetzung.

## KI-Zugang (Web und iPhone)

**Endpunkt**:
Die Basis-URL, die der Nutzer für seinen KI-Zugang einträgt, zum Beispiel `https://mein-server.example/v1`.
_Vermeiden_: Server-Adresse, API-URL, Host

**Ursprung**:
Schema, Host und Port eines Endpunkts, ohne Pfad. Der API-Key gehört zu genau einem Ursprung.
_Vermeiden_: Domain, Server

**Schnittstelle**:
Das Format, in dem die App mit dem Endpunkt spricht: OpenAI-kompatibel oder Anthropic. Ein Ursprung kann beide anbieten.
_Vermeiden_: Anbieter, Provider, API-Typ

**API-Key**:
Der Schlüssel, mit dem sich der Nutzer an seinem Endpunkt ausweist. Er liegt nur auf dem Gerät und gilt nur für den Ursprung, für den er eingegeben wurde.
_Vermeiden_: Token, Passwort, Zugangsdaten
