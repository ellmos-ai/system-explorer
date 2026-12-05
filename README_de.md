# system-explorer

<img src="assets/banner.png" width="100%" alt="System Explorer Banner">

[![Version](https://img.shields.io/badge/version-0.4.2-blue.svg)](pyproject.toml)
[![CI](https://github.com/ellmos-ai/system-explorer/actions/workflows/ci.yml/badge.svg)](https://github.com/ellmos-ai/system-explorer/actions/workflows/ci.yml)
[![Pytest](https://img.shields.io/badge/Pytest-256%20passed-brightgreen.svg)](tests)
[![Python 3.10 | 3.11 | 3.12 | 3.13](https://img.shields.io/badge/python-3.10%20%7C%203.11%20%7C%203.12%20%7C%203.13-blue.svg)](pyproject.toml)
[![Platforms](https://img.shields.io/badge/platform-Windows%20%7C%20Linux%20%7C%20macOS-lightgrey.svg)](pyproject.toml)
[![Privacy](https://img.shields.io/badge/privacy-100%25%20Offline%20%7C%20Zero--Egress-success.svg)](SECURITY.md)
[![Security](https://img.shields.io/badge/security-Local--First%20%7C%20Fail--Closed-orange.svg)](SECURITY.md)
[![Security SLA](https://img.shields.io/badge/security%20sla-48h%20response%20%7C%205d%20triage-blue.svg)](SECURITY.md)
[![Third-Party Audited](https://img.shields.io/badge/third--party-100%25%20permissive-brightgreen.svg)](THIRD_PARTY_LICENSES.md)
[![Level 1 SBOM](https://img.shields.io/badge/Level%201%20SBOM-Plain--Text-brightgreen.svg)](THIRD_PARTY_LICENSES.txt)
[![Beitragsrichtlinie](https://img.shields.io/badge/Beitragsrichtlinie-Guide-blue.svg)](CONTRIBUTING.md)
[![Dependabot](https://img.shields.io/badge/Dependabot-Aktiv-brightgreen.svg)](.github/dependabot.yml)
[![Geprüft: 2026-11-24](https://img.shields.io/badge/Gepr%C3%BCft-2026--11--24-brightgreen.svg)](https://github.com/ellmos-ai/system-explorer)
[![Verhaltenskodex](https://img.shields.io/badge/Contributor%20Covenant-2.1-4baaaa.svg)](CODE_OF_CONDUCT.md)
[![Code style: ruff](https://img.shields.io/badge/code%20style-ruff-000000.svg)](https://github.com/astral-sh/ruff)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Ecosystem: ellmos-ai](https://img.shields.io/badge/Ecosystem-ellmos--ai-blue.svg)](https://github.com/ellmos-ai)
[![Umbrella: open-bricks](https://img.shields.io/badge/Umbrella-open--bricks-purple.svg)](https://github.com/open-bricks)
[![LLM-Ready](https://img.shields.io/badge/LLM--Ready-llms.txt-blueviolet.svg)](llms.txt)
[![Produkt-Skill](https://img.shields.io/badge/Produkt--Skill-SKILL.md-blueviolet.svg)](SKILL.md)

**🇩🇪 Deutsch** | [🇬🇧 English](README.md) | 🛡️ [Sicherheitsrichtlinie](SECURITY.md) | 📝 [Changelog](CHANGELOG.md) | 🤝 [Beitragsrichtlinie](CONTRIBUTING.md) | 🤝 [Verhaltenskodex](CODE_OF_CONDUCT.md) | 🤖 [Produkt-Skill](SKILL.md) | 📋 [llms.txt](llms.txt) | 📜 [Drittanbieter-Lizenzen](THIRD_PARTY_LICENSES.md) | 📄 [Level 1 SBOM Text](THIRD_PARTY_LICENSES.txt) | ⚖️ [Notice](NOTICE)

> [!NOTE]
> Für einen LLM-optimierten Index und Schnellreferenz siehe [`llms.txt`](llms.txt) (Kompatibilitätsverweis: [`llm.txt`](llm.txt)) sowie den Produkt-Skill [`SKILL.md`](SKILL.md).

`system-explorer` erstellt evidenzbasierte Landkarten eines modularen
Agenten- und Softwaresystems. Das Werkzeug trennt zwei Schichten:

1. **Soll-Funktionen** – was das Gesamtsystem bereitstellen soll.
2. **Funktionsträger** – Skills, Repositories/Module, MCP-Schnittstellen,
   stacks, Akteure, Befehle oder sonstige Komponenten, die diese Funktionen
   tatsächlich oder voraussichtlich bereitstellen.

Diese Zuordnung macht volle, teilweise, fehlende, überlappende und negative
Coverage sichtbar. Eine Funktion ohne belegten Träger ist nicht bloß
„unbekannt“, sondern eine sichtbare Systemlücke.

## Schnellnavigation

| # | Abschnitt (DE) | Section (EN) | Anker |
|---|---|---|---|
| 01 | [Funktionen & Fähigkeiten](#sec-01) | [Features & Capabilities](#sec-01) | [`#sec-01`](#sec-01) |
| 02 | [Zielgruppen & Auffindbarkeit](#sec-02) | [Target Personas & Discoverability](#sec-02) | [`#sec-02`](#sec-02) |
| 03 | [Vergleichsmatrix vs. Alternativen](#sec-03) | [Comparative Matrix vs. Alternatives](#sec-03) | [`#sec-03`](#sec-03) |
| 04 | [Visuelle Systemarchitektur & Topologie](#sec-04) | [Visual Architecture & Topology](#sec-04) | [`#sec-04`](#sec-04) |
| 05 | [Evidenzbasierter Auflösungs-Lebenszyklus](#sec-05) | [Evidence-Backed Resolution Lifecycle](#sec-05) | [`#sec-05`](#sec-05) |
| 06 | [Schnellstart & CLI-Workflows](#sec-06) | [Quick Start & CLI Workflows](#sec-06) | [`#sec-06`](#sec-06) |
| 07 | [Begrenzte Scans & Fortschritt](#sec-07) | [Bounded Scans & Progress](#sec-07) | [`#sec-07`](#sec-07) |
| 08 | [Externe Composition- & Probe-Autoritäten](#sec-08) | [External Composition & Probe Authorities](#sec-08) | [`#sec-08`](#sec-08) |
| 09 | [Actual-Self Search Routing](#sec-09) | [Actual-Self Search Routing](#sec-09) | [`#sec-09`](#sec-09) |
| 10 | [Sicherheit & Wahrheitsschranken](#sec-10) | [Security & Truth Boundaries](#sec-10) | [`#sec-10`](#sec-10) |
| 11 | [Resolution als Soll-Evidenz](#sec-11) | [Resolution as Desired Evidence](#sec-11) | [`#sec-11`](#sec-11) |
| 12 | [Explizite Funktions-Äquivalenz](#sec-12) | [Explicit Function Equivalence](#sec-12) | [`#sec-12`](#sec-12) |
| 13 | [Governance- & Laufzeit-Invarianten](#sec-13) | [Governance & Runtime Invariants](#sec-13) | [`#sec-13`](#sec-13) |
| 14 | [Bundles & Partner](#sec-14) | [Bundles & Partners](#sec-14) | [`#sec-14`](#sec-14) |
| 15 | [Ökosystem & Geschwisterwerkzeuge](#sec-15) | [Ecosystem & Sibling Tools](#sec-15) | [`#sec-15`](#sec-15) |
| 16 | [Tests, Verifikation & Qualitätssicherung](#sec-16) | [Testing, Verification & Quality Assurance](#sec-16) | [`#sec-16`](#sec-16) |
| 17 | [Drittanbieter-Lizenzen & Level 1 SBOM](#sec-17) | [Third-Party Licenses & Level 1 SBOM](#sec-17) | [`#sec-17`](#sec-17) |
| 18 | [Gesetzlicher Haftungsausschluss & Reaktions-SLA (§ 521 BGB)](#sec-18) | [Statutory Disclaimer & Response SLA (§ 521 BGB)](#sec-18) | [`#sec-18`](#sec-18) |

<a id="sec-01"></a><a id="funktionen"></a>
## Funktionen

- Bounded Scanner für Manifeste, Skills, Einstiegspunkte und Dokumentenlinks
- Typisierte Steuerungskarten für `AGENTS.md`, `CLAUDE.md`, `README.md`,
  Policies, Decisions, frei konfigurierte Steuerdokumente und Entry-Verzeichnisse
- Registry-, Datenbank- und Cloudkarten mit Tabellen, Ist-/Soll-Datenakteuren,
  Transferwegen und reinen Credential-Referenzen
- Lokale SQLite-Evidenzregistry mit URI, Locator, Hash und zeitlichem Kontext
  statt kopierter Quelldaten
- Soll-Spezifikation für Funktionen, Träger, Coverage und Struktur
- Transcript-Adapter für Codex, Claude Code, Claude Desktop, Gemini/agy, Kimi
  und generisches JSONL
- Ein opt-in, standardmäßig deaktivierter Provider-Native Hook-Vertrag, der nur
  redigierte Call-/Result-/Error-Metadaten und Quell-Hashes speichert
- Ist-, Soll-, Diff- und Coverage-Karten als JSON, ASCII, Mermaid und HTML
- Föderierte Kartenimporte/-exporte mit geräteidentischen Sichten,
  Systemgrenzen und Gesamtsystemanalyse
- Private/halb-offene Server-Checks, Schutzbedarfsabdeckung,
  Kosten-/Lokalitätsvergleiche und Purpose-Checks für einzelne Module oder Repos
- LLM-Trace- und LLM-Action-Karten für Sessions und CLI-, API-, Tool- und
  Systemverbindungswege
- Funktionswegekarten von Einstiegspunkten und Akteuren über Träger bis zu
  Funktionen, Ausgaben und systemübergreifenden Handoffs
- Kristallisation peripherer Ressourcen für installierte Software, externe
  Module, Repositories, Skripte und Skills inklusive LLM-Steuerweg,
  Flexibilität und evidenzpflichtigem Token-Sparpotenzial
- Additive V4-Composition-Verträge für Bundles, Kataloge, Systeme,
  Soll-Instanzen, Resolution-Tests und Fleets
- Deterministische gepinnte Read-Only-Auflösung mit Profilen, Unterdrückungen,
  Root-Containment und kanonischen Inhalts-Hashes
- Flottenauflösung über Hosts: stabile Fleet-IDs getrennt von relativen
  Manifestpfaden, bewahrte Host-Bindungen, begründete Soll-Abweichungen und
  blockierende Lücken getrennt von tolerierten
- Typisierte Read-Only-Bridge von `system-explorer.resolution.v1` in Soll- und
  Coverage-Evidenzen mit Anforderungsschwere und Providerüberlappung
- Explizite gehashte Funktionsäquivalenzverträge zwischen abweichenden
  Soll- und Ist-Funktions-IDs ohne Namens- oder Ergebnisheuristik
- Optionale ApiProber-Evidenzaufnahme für autorisierte passive REST-Checks
- `ai-media-editor`-Konnektor für erklärvideotaugliche Storyboards,
  Sprechertexte und Mermaid-Visuals aus analysierten Systemkarten
- Sichere idempotente Repository-/Bundle-Diagrammpflege mit Dry-Run,
  Lock/Dirty-Gates, atomarem Readback und optionalem Commit und Push
- Lokale Weboberfläche mit evidenzbezogenen Detailansichten
- optionaler GET-only-Panel-Mount für den vorhandenen Host `ellmos-unified-gui`
- Rein lesende, promptgestützte Änderungsvorschläge mit Pflicht-Gates
- Pfad-Probing-Pläne für externe, budgetierte Schwarmtests

<a id="sec-02"></a><a id="zielgruppen--auffindbarkeit"></a>
## Zielgruppen & Auffindbarkeit

`system-explorer` richtet sich an autonome Agentenschwärme, Plattformentwickler und Sicherheitsprüfer, die kryptographische Gewissheit über verfügbare Systemfähigkeiten benötigen:

- **[PERSONA-01] Entwickler autonomer KI-Agenten & Schwarm-Architekten**: Überprüfen, ob Werkzeuge, Skills und MCP-Endpunkte tatsächlich existieren und den geforderten Signaturen entsprechen, bevor Aufgaben delegiert werden – schützt vor Werkzeughalluzinationen und Konflikten.
  * *High-Intent-Suchbegriffe*: `ai agent capability discovery tool`, `mcp endpoint verification python`, `tool hallucination prevention multi-agent`.
- **[PERSONA-02] Enterprise-Systemarchitekten & SREs (Architecture Drift Detection)**: Erkennen architektonische Abweichungen (Drift) zwischen intendierten Systemmodellen (Soll-Funktionen) und realen Implementierungen (Funktionsträgern) über Repository-Grenzen hinweg.
  * *High-Intent-Suchbegriffe*: `evidence-backed system cartography`, `architecture drift detection python`, `function carrier coverage analysis`.
- **[PERSONA-03] Local-First- & Souveräne Softwareentwickler**: Analysieren Systemtopologien und periphere Softwareressourcen 100% offline ohne Cloud-Abhängigkeiten oder Telemetrie-Egress.
  * *High-Intent-Suchbegriffe*: `local-first software system mapping`, `zero-egress architecture visualizer`, `offline system topology explorer`.
- **[PERSONA-04] Sicherheits-, Compliance- & Governance-Auditoren**: Auditieren die Provenienz von Komponenten über Ed25519-signierte Actual-Self-Belege, SHA-256-Inhaltsprüfsummen, unprivilegierte Ausführung (`RunAsInvoker`) und 100% permissive Open-Source-Lizenzen.
  * *High-Intent-Suchbegriffe*: `ed25519 signed capability receipts`, `open-source sbom verification python`, `unprivileged runasinvoker architecture`.

<a id="sec-03"></a><a id="vergleichsmatrix--alternativen"></a>
## Vergleichsmatrix & Alternativen

`system-explorer` verfolgt ein neuartiges Architekturparadigma im direkten Vergleich zu statischen Wikis, APM-Tracing-Plattformen, Graph-Datenbanken und gängigen Code-Lintern:

| Dimension / Fähigkeit | system-explorer (ellmos-ai) | Statische Wikis / Dokumentation (Confluence / Markdown) | APM / Distributed Tracing (Datadog / Jaeger) | Graph-Datenbanken (Neo4j / Memgraph) | Generische Linter / Dependency-Checker |
|:---|:---|:---|:---|:---|:---|
| **Kartiermodell** | **Zweistufig: Soll-Funktionen vs. belegte Träger** | Statischer Text, driftet schnell von der Realität ab | Nur Laufzeit-HTTP/RPC-Netzwerk-Traces | Reine Graph-Kanten ohne Träger-/Funktionssemantik | Nur Paketbaum / Import-Graph |
| **Evidenzbasis** | **SHA-256-Hashes, URIs & Ed25519-Signaturbelege** (`INV-EVID-02`, `INV-ED25519-07`) | Subjektive menschliche Behauptungen / Notizen | Unsignierte Telemetrie-Spans | Benutzerdefinierte Schemata | AST- / requirements.txt-Parsing |
| **Drift-Erkennung** | **Automatisches Diffing von Soll vs. Ist-Coverage** (`INV-FAIL-03`) | ❌ Manuelle, fehleranfällige Revision | ⚠️ Nur Anomalien, kein Soll-Modell-Vergleich | ⚠️ Erfordert komplexe Cypher-Abfragen | ❌ Keine (prüft nur Syntax/Deps) |
| **Netzwerk & Datenschutz** | **100% Local-First / Zero-Egress** (`INV-LOCAL-01`) | ❌ Cloud-SaaS oder interner Webserver | ❌ Massiver Telemetrie-Egress in Fremdclouds | Lokaler Daemon oder Cloud-Cluster | Lokale Ausführung |
| **Evidenzspeicherung** | **Lokales SQLite mit URIs & Hashes (kein Rohpayload)** | Volltext-Artikel & Datei-Anhänge | Riesige SaaS-Log-/Trace-Speichermengen | Schwerer Graph-DB-Plattenverbrauch | Flüchtig / In-Memory |
| **Ausführungs-Overhead** | **Begrenzter Scan mit Timeout & Transaktions-Rollback** (`INV-TIME-08`) | Schreib-/Lesezugriffe im Web | Permanenter Hintergrund-Daemon (CPU/RAM) | ⚠️ Hoher JVM- / Speicher-Overhead | Kurzer CLI-Aufruf |
| **Multi-Host-Parität** | **Strikte Host-Trennung** (`WORKSTATION-LG` vs `ASUS-GEI`, `INV-SCOP-06`) | Ein globaler Arbeitsbereich | Verteilte Trace-Korrelation | Einzelner DB-Cluster | Host-agnostisch |
| **Visualisierung** | **Native Mermaid-Diagramme, Sequenzabläufe & Web-UI** | Statisch eingebettete Bilder | Proprietäres Web-Dashboard | Graph-Explorer-Oberfläche | Terminal-Text |
| **Agenten-/LLM-Readiness**| **Maschinenlesbare `llms.txt`, JSON-Export & CLI** | ⚠️ Token-intensives HTML-/Markdown-Scraping | ❌ Inkompatibel mit lokalen Agenten-Prompts | ❌ Komplexe Abfragesprache nötig | Terminal-JSON/Text |
| **Rechteprofil** | **Unprivilegierter Benutzermodus (`RunAsInvoker`)** (`INV-NON-05`) | Benutzerrechte | Oft Root-/Agent-Daemon erforderlich | Service-Daemon | Benutzerprozess |

<a id="sec-04"></a><a id="systemarchitektur"></a>
## Systemarchitektur

### ASCII Vier-Ebenen-Architekturtopologie

```text
+----------------------------------------------------------------------------------------+
[EBENE 1: CLI-LAUFZEITEN, BENUTZEROBERFLÄCHEN & AUTOMATIONS-EINSTIEGSPUNKTE]
------------------------------------------------------------------------------------------
 +-------------------------+  +-------------------------+  +--------------------------+
 |  system-explorer CLI    |  |  Lokales Web-Dashboard  |  |  Transkript- & Probe-    |
 |  (scan, ingest, map,    |  |  (127.0.0.1:8765        |  |  Adapter (Codex, Claude, |
 |   system-resolve, etc.) |  |   nur Loopback)         |  |   Gemini/agy, Kimi)      |
 +-------------------------+  +-------------------------+  +--------------------------+
                                           |
                                           v
+----------------------------------------------------------------------------------------+
[EBENE 2: SOVEREIGN CARTOGRAPHY ENGINE & DRIFT-DETEKTION]
------------------------------------------------------------------------------------------
 +------------------------------------------------------------------------------------+
 | Bounded Scanner Engine  | V4 Composition Resolver | Actual-Self Search Router      |
 | - Manifeste, Skills     | - Pinned Subsystem Refs | - Ed25519 Receipt Verifier     |
 | - Steuerdokumente       | - Provider-Kardinalität | - Scoped Decision Authority    |
 | - Funktionsträger       | - Strikte Host-Bindung  | - Gehashte Funktionsäquivalenz |
 +------------------------------------------------------------------------------------+
                                           |
                                           v
+----------------------------------------------------------------------------------------+
[EBENE 3: SQLITE EVIDENZ-LEDGER, ED25519 SUCH-QUITTUNGEN & TRUST STORE]
------------------------------------------------------------------------------------------
 +-------------------------+  +-------------------------+  +--------------------------+
 | Lokales SQLite Evidenz- |  | Receipt Trust Store     |  | Exporter & Storyboard-   |
 | Ledger (URIs, Locators, |  | (Ed25519 Public Keys,   |  | Pipeline (JSON, Mermaid, |
 |  SHA-256 Prüfsummen)    |  |  Datei-SHA-256-Pins)    |  |  ASCII, HTML, ai-media)  |
 +-------------------------+  +-------------------------+  +--------------------------+
                                           |
                                           v
+----------------------------------------------------------------------------------------+
[EBENE 4: AIR-GAP SCHUTZPERIMETER, ZERO-EGRESS & GOVERNANCE-GRENZE]
------------------------------------------------------------------------------------------
 +-------------------------+  +-------------------------+  +--------------------------+
 | 100% Local-First        |  | Fail-Closed Anti-Drift  |  | Unprivilegierte Ausf.    |
 | - Kein Netzwerk-Egress  |  | - Mismatch -> Blockiert |  | - RunAsInvoker User Mode |
 | - Loopback 127.0.0.1    |  | - 0 Ziel-Mutation       |  | - 48h Reaktions-SLA      |
 +-------------------------+  +-------------------------+  +--------------------------+
+----------------------------------------------------------------------------------------+
```

`system-explorer` strukturiert Erkennung, Evidenzerfassung, deterministische Auflösung und Governance-Gates in eine saubere, geschichtete lokale Architektur:

```mermaid
flowchart TD
    subgraph UI_CLI["Client-, CLI- & Web-Oberfläche"]
        CLI["system-explorer CLI<br/>(ingest, scan, system-resolve, coverage)"]
        WebUI["Lokales Web-Dashboard<br/>(127.0.0.1:8765 / Nur Loopback)"]
        Exporter["Karten- & Storyboard-Exporter<br/>(JSON, Mermaid, ASCII, HTML)"]
    end

    subgraph Discovery["Bounded Scanner & Harvester-Engine"]
        Scanner["Manifest- & Skill-Scanner<br/>(ellmos.module.v2, Skills, Entry-Points)"]
        Adapters["Transkript-Adapter<br/>(Codex, Claude, Gemini/agy, Kimi)"]
        Resources["Ressourcen-Harvester<br/>(Software-Befehle, DBs, Registries)"]
    end

    subgraph Storage["Unveränderliche Evidenzschicht"]
        DB[("Lokaler SQLite-Evidenzspeicher<br/>(URIs, Locatoren, SHA-256-Hashes)")]
        TrustStore["Receipt-Trust-Store<br/>(Ed25519-Public-Keys, Schlüssel-Pins)"]
    end

    subgraph Engine["Auflösungs- & Bridge-Engine"]
        Resolver["V4 Composition- & Fleet-Resolver<br/>(Instanzabgleich, Bundles, Kataloge)"]
        Bridge["Resolution-Bridge<br/>(Soll- vs. Ist-Coverage, Lücken)"]
        Equiv["Funktionsäquivalenz-Bridge<br/>(Typisierte gehashte Äquivalenzverträge)"]
        Router["Actual-Self Search Router<br/>(Ed25519-signierte Receipt-Validierung)"]
    end

    subgraph Governance["Governance & Invarianten-Gate"]
        Gate{"Fail-Closed Invarianten-Gate<br/>(All-or-Nothing-Validierung)"}
        StatusPass["Verifizierte Systemkarte<br/>(Volle / Teilweise / Deklarierte Coverage)"]
        StatusFail["Blockierte Resolution<br/>(Quarantäne / Sichtbare Lücke / 0 Mutation)"]
    end

    CLI --> Scanner
    CLI --> Adapters
    CLI --> Resources
    Scanner --> DB
    Adapters --> DB
    Resources --> DB
    WebUI --> DB

    DB --> Resolver
    DB --> Bridge
    TrustStore --> Router
    Resolver --> Gate
    Bridge --> Gate
    Equiv --> Gate
    Router --> Gate

    Gate -->|Evidenz & Hash gültig| StatusPass
    Gate -->|Abweichung / Fehlende Autorität| StatusFail
    StatusPass --> Exporter
    StatusFail --> Exporter
```

### Lokales Web-Dashboard & Terminal-Workflow-Vorschau

<img src="README/screenshots/dashboard_view.png" width="100%" alt="System Explorer Lokales Web-Dashboard">

<img src="assets/terminal-workflow.svg" width="100%" alt="System Explorer Terminal-Workflow-Vorschau">

<a id="sec-05"></a><a id="evidenzbasierter-auflösungs-lebenszyklus"></a>
## Evidenzbasierter Auflösungs-Lebenszyklus

Das folgende Sequenzdiagramm veranschaulicht den Lebenszyklus von begrenzter Systementdeckung, Hash-gepinnter Authority-Receipt-Validierung, All-or-Nothing-Auflösung und Drift-Erkennung:

```mermaid
sequenceDiagram
    autonumber
    actor Dev as Operator / Agent
    participant CLI as System Explorer CLI
    participant Scanner as Scanner & Harvester
    participant Store as Lokaler SQLite Evidence Store
    participant Resolver as Resolution- & Bridge-Engine
    participant Gate as Governance- & Drift-Detektor
    participant Output as Exporter / Lokale UI (127.0.0.1)

    Dev->>CLI: system-explorer ingest --config explorer.json
    CLI->>Scanner: Bounded Scan (Manifeste, Skills, Dokumente, Einstiegspfade)
    Scanner->>Store: Unveränderliche Evidenzen speichern (URI, Locators, SHA-256 Hashes)
    
    Dev->>CLI: system-explorer system-resolve instance.v1.json --catalog bundles.catalog.v1.json
    CLI->>Resolver: Soll-Spezifikationen gegen Ist-Funktionsträger auflösen
    Resolver->>Store: Entscheidungs- & Policy-Authority-Receipts abfragen
    Store-->>Resolver: Verifizierte Hash-gepinnte Receipts (document:decision / policy)
    
    Resolver->>Gate: Kardinalität & Authority Receipts evaluieren (All-or-Nothing)
    alt Validierung erfolgreich & Evidenz übereinstimmend
        Gate-->>Resolver: Coverage verifiziert (Voll / Partiell / Deklariert)
        Resolver->>Output: Aufgelöste System-Map ausgeben (JSON / Mermaid / HTML)
        Output-->>Dev: Coverage-Bericht & lokales Dashboard auf 127.0.0.1:8765
    else Fehlende Authority oder Hash-Drift erkannt
        Gate-->>Resolver: Konflikt / Manipulation / Fehlende Authority (Fail-Closed)
        Resolver->>Output: Blockierte Resolution ausgeben (Unavailable / Quarantänisiert)
        Output-->>Dev: Sichtbare Lücke & Drift-Warnung (0 Zielsystem-Mutation)
    end
```

<a id="sec-06"></a><a id="schnellstart"></a>
## Schnellstart

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -e .
system-explorer init --config explorer.json
system-explorer ingest --config explorer.json --time-budget-seconds 300
system-explorer coverage --config explorer.json
system-explorer assess --config explorer.json
system-explorer map --config explorer.json --view control --format mermaid
system-explorer map --config data-cloud.json --view data --format html --output data-map.html
system-explorer documents --config explorer.json --role policy
system-explorer register X:\system\SPECIAL-ENTRY.md --role control --entry --config explorer.json
system-explorer map --config explorer.json --view coverage --format html --output map.html
system-explorer map-export --config explorer.json --view all --output system-map-WORKSTATION.json
system-explorer map-import system-map-LAPTOP.json --config explorer.json
system-explorer map --config explorer.json --view llm-traces --system LAPTOP
system-explorer map --config explorer.json --view federation
system-explorer server-check --config deployment.json
system-explorer provider-refresh --config deployment.json
system-explorer purpose-check --target carrier:system-explorer --config deployment.json
system-explorer resources --config software-resources.json
system-explorer software-endpoints --config software-resources.json --refresh
system-explorer map --config software-resources.json --view resources
system-explorer explain-video --config explorer.json --output explainer-package --media-editor ..\ai-media-editor --probe
system-explorer diagrams --repo C:\_Local_DEV\repos\my-module
system-explorer diagrams --bundle .\bundles\media.bundle.v1.json --apply --commit --push
system-explorer manifest-validate C:\path\to\a-system-repo
system-explorer component-registry-check component.registry.bindings.v1.json --bundle-root bundles
system-explorer system-resolve instance.v1.json --catalog bundles.catalog.v1.json --registry-bindings component.registry.bindings.v1.json
system-explorer fleet-resolve fleet.v1.json --catalog bundles.catalog.v1.json
system-explorer coverage --config explorer.json --resolution resolved-system.json
system-explorer coverage --config explorer.json --equivalence function-equivalence.json
system-explorer import-resolution resolved-system.json --config explorer.json
system-explorer import-function-equivalence function-equivalence.json --config explorer.json
system-explorer test-resolve system-test.v1.json --catalog bundles.catalog.v1.json
system-explorer serve --config explorer.json
```

Standardmäßig bindet die Oberfläche ausschließlich an `127.0.0.1:8765`.

### Mit deinem LLM installieren

```text
Installiere und verifiziere https://github.com/ellmos-ai/system-explorer (Release-Tag/Commit-Pin bevorzugen, keine ungeprüften curl|sh-Pipes):
1. Lies zuerst llms.txt und SKILL.md im Repo-Root.
2. Erstelle eine isolierte Umgebung (.venv) und führe den Installationsbefehl aus llms.txt aus.
3. Prüfe die Installation mit dem Verifikationsbefehl (--help / pytest) und berichte das Ergebnis.
```

<a id="sec-07"></a><a id="begrenzte-scans-und-fortschritt"></a>
## Begrenzte Scans und Fortschritt

`scan` und die Scanphase von `ingest` haben ein standardmäßiges CLI-Zeitbudget
von 300 Sekunden. Jeder Root wird als eigener transaktionaler Checkpoint
abgearbeitet. Tritt vor dem Commit ein Fehler auf, wird die offene
Root-Transaktion zurückgerollt; bereits abgeschlossene Roots bleiben konsistent
gespeichert. Tritt ein Fehler exakt an einer nicht mehr offenen
Commit-Grenze auf, meldet die Telemetrie `root_commit_state_uncertain`, statt
fälschlich ein Rollback zu behaupten. Im JSONL-Modus werden Fortschritt und
CLI-Fehler ausschließlich als JSONL auf `stderr` geschrieben, während das
Endergebnis ausschließlich auf `stdout` landet.

```powershell
python -m system_explorer.cli scan `
  --config C:\path\to\system-explorer.json `
  --time-budget-seconds 900 `
  --progress jsonl `
  --progress-interval-seconds 5
```

`--progress off` schaltet die Telemetrie ab. `--time-budget-seconds 0`
deaktiviert die Frist explizit; für unbeaufsichtigte Läufe wird das nicht
empfohlen. `Strg+C` beendet mit Exit-Code 130 und rollt eine offene
Transaktion zurück. Ein Resume-Cursor existiert noch nicht: Der nächste Lauf
scannt die Roots erneut und nutzt idempotente Upserts. Ein harter
Prozessabbruch kann weiterhin SQLite-Recovery-Artefakte erzeugen und ist kein
kontrollierter Shutdown.

In einem zusätzlichen Git-Worktree kann ein global editable install noch auf
einen anderen Klon verweisen. Für einen belegbar korrekten Testlauf daher
entweder ein isoliertes venv im Worktree nutzen oder seine Source explizit
voranstellen:

```powershell
$env:PYTHONPATH = (Resolve-Path .\src).Path
python -m unittest discover -s tests -v
python -m ruff check src tests
```

Eigene Steuerdateien werden über `control_documents` (Glob, Rolle,
Entry-Flag), Einstiegsverzeichnisse über `entry_directories` konfiguriert. Die
Control- und Baumansichten zeigen aufgelöste und fehlende Pointer zusammen
mit ihrer Quellzeile. Weitere Dokumente lassen sich auch interaktiv über CLI
und lokale Weboberfläche registrieren und wiederfinden.

Die Data-Sicht erkennt JSON-Registries und SQLite-Schemata automatisch.
Weitere Registries, Datenbanken, Tabellenzwecke, Schreiber/Leser,
Cloud-Anbindungen, direkte oder indirekte Spiegel und Credential-Referenzen
werden neutral per Konfiguration beschrieben; siehe
[`examples/data-cloud.json`](examples/data-cloud.json). Credential-Werte
werden weder gelesen noch gespeichert.

Systemidentität wird unter `system` definiert; `map_imports`, `connections`
und `handoffs` bilden externe Karten, SSH/Tailscale-Verbindungen und
asynchrone `.SYNC`-Übergaben ab. Jede Domänenansicht kann in CLI und UI auf ein
Herkunftssystem eingeschränkt oder über alle verfügbaren Karten kombiniert
werden. Siehe [`docs/FEDERATED-MAPS.md`](docs/FEDERATED-MAPS.md) und
[`examples/deployment-federation.json`](examples/deployment-federation.json).

Server- und Repository-Zwecke werden als Kriterien statt als bloße Etiketten
bewertet. Regeln für private Server, halb-offene Dienste, ApiProber und
Kostenvergleiche stehen in
[`docs/DEPLOYMENT-PURPOSE-MODEL.md`](docs/DEPLOYMENT-PURPOSE-MODEL.md); eine
datierte Provider-Baseline liegt in
[`docs/CLOUD-SERVER-BASELINE_2026-07-29.md`](docs/CLOUD-SERVER-BASELINE_2026-07-29.md).

Installierte Software wird nicht automatisch mit LLM-Nutzbarkeit gleichgesetzt.
`software_resources` und eine begrenzte `software_discovery.commands`-Allowlist
registrieren Ressource, Funktion und Steuerweg. `◆`, `◇`, `△`, `○` und `?`
markieren native, direkte, indirekte, reine Referenz- und unbelegte
LLM-Bereitschaft.
`software-endpoints --refresh` überführt dieselbe Evidenz in die deterministische
Projektion `system-explorer.software-endpoint-registry.v1`. Sie enthält nur typisierte
Ressourcen-, Schnittstellen-, Funktions-, Akteurs-, Bereitschafts- und beobachtete
Installationsfelder; Rohinhalte, Credential-Werte und Zielsystemmutationen bleiben
ausgeschlossen. Der Inhalt ist gehasht und wird gegen
[`schemas/software-endpoint-registry.v1.schema.json`](schemas/software-endpoint-registry.v1.schema.json)
validiert. Die Regeln und Wahrheitsschranken stehen in
[`docs/CRYSTALLIZED-RESOURCES.md`](docs/CRYSTALLIZED-RESOURCES.md); eine
neutrale Konfiguration liegt in
[`examples/software-resources.json`](examples/software-resources.json).

Die V4-Verträge, Hashregeln, Output-/Log-Bindings und CLI-Grenzen stehen in
[`docs/V4-COMPOSITION-CONTRACTS.md`](docs/V4-COMPOSITION-CONTRACTS.md).
`manifest-validate` prüft wahlweise eine Datei oder einen ganzen Repo-Baum.
`component-registry-check` validiert typisierte Bundle-Refs gegen exakt
gehashte native Quellen und berechnet `declared_only`-Gates
vorkommensbezogen. `system-resolve --registry-bindings` konsumiert genau
diese kanonische Logik; ein zweiter Resolver im Manifest-Repository ist nicht
erforderlich. Hostbezug und Beobachtungszeit gehören nur in explizit erzeugte
Receipts, nicht in das hostneutrale Binding-Manifest.
Resolverausgaben werden nur bei explizitem `--output` atomar geschrieben;
Runtime-Aktionen und Zielsystemmutationen bleiben ausgeschlossen.

<a id="sec-08"></a><a id="externe-composition--und-probe-autorit-ten"></a><a id="externe-composition--und-probe-autoritäten"></a>
## Externe Composition- und Probe-Autoritäten

Kardinalitätsregeln werden ausschließlich über eine versionierte,
SHA-256-gepinnte externe Referenz konsumiert. Der Evaluator prüft `exact`,
`min` und `max` je Scope, Provider, Komponente und Funktion und trennt
absichtliche Überlappung, Doppelbelegung und echten Konflikt. Fehlende,
abgelaufene oder widersprüchliche Regeln blockieren das Proposal-Gate; eine
zweite lokale Regelautorität wird nicht erzeugt.

Externe Schwarmresultate lassen sich als referenzielle Probe-Receipts importieren:

```powershell
system-explorer import-probe-receipt probe-receipt.json --config explorer.json `
  --source-sha256 <autorisierter-source-sha256> --runner-id runner-1 --task-id task-1
```

Der Import prüft Provenienz, Identitäten, Source-/Content-Hash und Idempotenz
und speichert nur Evidenz-Metadaten und einen Index. Ein Receipt allein beweist
weder Function Coverage noch Actual-Self-Identität oder Autorisierung.

Für ein gepinntes externes `ellmos.stack.v2`-Schema wird
`--stack-schema-pin stack-schema-pin.json` an `system-resolve` übergeben. Eine
fehlende, abgelaufene, hashabweichende oder inkompatible Quelle blockiert die
Auflösung; das externe Schema wird vor Ort geprüft und nicht kopiert.

Der Standard bleibt fail-closed, wenn eine erforderliche Komponente nur
deklariert ist. Für das Vollinventar eines Entwicklungssystems, das bewusst
geplante und inaktive Bundles enthält, kann
`--emit-blocked-resolution` eine source-verifizierte Resolution für
rein lesende Identitäts- und Evidenzprüfungen ausgeben. Jedes betroffene
Bundle bleibt `blocked`; alle seine Komponenten und Funktionen werden als
`unavailable` operativ quarantänisiert, während ihr deklarierter Zustand als
Evidenzmetadatum erhalten bleibt. Die Ausgabe wird als
`blocked-evidence-only` markiert; der Schalter erteilt weder eine
Runtime-Aktivierung noch einen ausführbaren Provider.

<a id="sec-09"></a><a id="actual-self-search-routing"></a>
## Actual-self Search Routing

`import-actual-self` nimmt eine gehashte und Ed25519-signierte
`ellmos.actual-self-component-receipt.v1` aus einer nativen
Laufzeitabfrage auf. Stable Ref, Registry-Hash, Source-/Record-ID,
Hostscope, Ablaufzeit und exakte Funktions-IDs müssen mit einer bereits
source-verifizierten Resolution übereinstimmen. Der Producer – zum Beispiel
`access_surface:controlcenter` – bleibt Evidenzursprung und wird nicht zum
Funktionsprovider umgedeutet. `declared`, `inferred`, fremde Hosts,
abgelaufene Receipts und Namensähnlichkeit liefern keine Verfügbarkeit.
Erlaubte Signer, Hosts, Adapter, Receipt-Schemata und Maximal-TTL stammen
aus dem lokalen content-gehashten
`system-explorer.receipt-trust-store.v1`; die Abfrage kann keinen eigenen
Trust-Key mitgeben. Zusätzlich muss `receipt_trust_store_sha256` in der
lokalen Explorer-Konfiguration den SHA-256 der Trust-Store-Datei getrennt
pinnen; der im Store hinterlegte Content-Hash ist kein Trust-Root. Jeder
Signer-Datensatz pinnt zusätzlich den SHA-256 der referenzierten
Public-Key-Datei. Dieser Schlüssel-Pin wird bei jeder Verifikation erneut
geprüft, sodass eine ausgetauschte PEM-Datei nicht durch einen
unveränderten Trust-Store autorisiert werden kann.

```powershell
system-explorer search-route search-query.json `
  --config explorer.json `
  --resolution resolved-system.json `
  --actual-self controlcenter-native-readback.json `
  --authority-receipt scoped-decision-receipt.json `
  --output search-receipt.json
```

`search-route` akzeptiert keine Freitextsuche. Exakte Treffer, semantisches
Ranking und ControlCenter-Lexikalsuche dürfen nur typisierte Stable-Refs
liefern. System Explorer filtert diese anschließend gegen
Registry-Identität, Actual-Self-Evidenz und scopespezifische Coverage.
Scores werden ausschließlich innerhalb ihrer explizit benannten
`score_domain` verglichen. Mehrdeutigkeit bleibt fail-closed.

Die erzeugte `ellmos.search-routing-receipt.v1` ist standardmäßig
read-only und führt kein Tool aus. Eine explizit angeforderte ausführbare
Auswahl erfordert zusätzlich passende, separat signierte
`ellmos.search-authority-receipt.v1`-Referenzen. Die Abfrage enthält nur deren
Stable-Refs; eingebettete oder selbst-behauptete Authority-Felder sind
ungültig. Eine `delegated-avatar-decision` gilt nur innerhalb ihrer
Komponenten-, Capability-, Query-, Host- und Systemscopes und erfordert
Delegationsreferenz, Evidenzreferenzen, Mindestvertrauen, Frische und
Freiheit von Konflikten. Die Policy des Signers muss die Delegationsreferenz
explizit erlauben. Signer-Aussteller und `scope.host_ids` müssen zum Host
der aktuell aufgelösten Systeminstanz passen; ein Multi-Host-Signer erlaubt
kein Replay auf fremden Hosts. Eine reine TOM_lm-Vorhersage ist keine
Authority. Gespeicherte Actual-/Authority-Receipts werden bei jeder Suche
erneut kryptographisch verifiziert; ein manipulierter SQLite-Metadatensatz
genügt nicht. Jede Authority-`evidence`- und -`conflicts`-Referenz muss
sich zudem eindeutig im lokalen Evidence Store mit exakt deklariertem
SHA-256 und autorisierendem Quelltyp `document:decision` oder
`document:policy` auflösen lassen. Externe oder read-only Belege, fehlende,
gelöschte, mehrdeutige oder hashabweichende Einträge blockieren ausführbare
Authority.

### 9.1 Actual-Self-Receipt-Verifikation & Search-Routing-Ablauf

Das folgende Sequenzdiagramm veranschaulicht den kryptographischen Ablauf der Ed25519-Trust-Store-Verifikation, der Actual-Self-Readback-Gültigkeitsprüfung und des Fail-Closed Search-Routings:

```mermaid
sequenceDiagram
    autonumber
    actor Caller as Agent / Aufrufer
    participant CLI as System Explorer (search-route)
    participant Trust as Receipt-Trust-Store (Ed25519)
    participant Evidence as SQLite-Evidenz-Store
    participant Router as Actual-Self Search Router
    participant Gate as Fail-Closed Sicherheits-Gate

    Caller->>CLI: search-route (Kandidaten, Resolution, Actual-Self, Autorität)
    CLI->>Trust: Validiere Ed25519 Key-Pin & Store SHA-256 Digest
    Trust-->>CLI: Öffentlicher Schlüssel & Signer-Policy validiert
    CLI->>Router: Übermittle typisierte Kandidaten & Score-Domain
    Router->>Evidence: Prüfe Decision- & Policy-Provenienz (URIs & Prüfsummen)
    Evidence-->>Router: Verifizierte lokale Evidenz-Einträge (document:decision / policy)
    Router->>Gate: Evaluiere Scopes, Host-IDs & delegierte Autoritäts-Receipts
    alt Kryptographische Verifikation erfolgreich & Scope gültig
        Gate-->>Router: Autorisierte Auswahl verifiziert
        Router->>CLI: Erstelle ellmos.search-routing-receipt.v1 (Readback-Verifiziert)
        CLI-->>Caller: Routing-Receipt ausgegeben (Status: AUTHORIZED)
    else Manipulation, Ablauf, Scope-Fehlschlag oder Foreign-Host-Replay
        Gate-->>Router: Sicherheitsverletzung oder Mehrdeutigkeit erkannt (Fail-Closed)
        Router->>CLI: Auswahl unter Quarantäne (Keine Werkzeugausführung)
        CLI-->>Caller: Blockiertes Receipt ausgegeben (Status: BLOCKED)
    end
```

Der `ai-media-editor`-Konnektor materialisiert einen UC6-Handoff mit
Storyboard, deutschem Sprechertext und Mermaid-Visuals aus ausgewählten
Karten. Er rendert Medien nicht stillschweigend selbst und kopiert keine
Roh-Evidenzen. Der separate Repository-Diagrammadapter schreibt nur eine
markierte generierte Dokumentationsdatei in explizit benannte Git-Roots;
Dry-Run ist Standard. Vertrag und Sicherheitsgates stehen in
[`docs/CONNECTOR-ADAPTERS.md`](docs/CONNECTOR-ADAPTERS.md).

<a id="sec-10"></a><a id="sicherheit-und-wahrheitsschranken"></a>
## Sicherheit und Wahrheitsschranken

- Quellen verbleiben am Ort; es werden nur Referenzen und Prüfsummen gespeichert.
- Prompt- und Transkriptinhalte werden nicht gespeichert.
- Eine Manifest-Deklaration belegt keine tatsächliche Nutzung.
- Ein Toolaufruf belegt erfolgreiche Funktionsausführung nur zusammen mit
  Ergebnis, Readback oder Test.
- Das Modul erzeugt Vorschläge, verändert aber keine Zielsysteme.
- Neuere Evidenz gewinnt nur innerhalb derselben Relation; ältere positive
  Evidenz kann negative Evidenz nicht überdecken.

Details stehen in [ARCHITECTURE.md](ARCHITECTURE.md), Datenregeln in
[`docs/EVIDENCE-MODEL.md`](docs/EVIDENCE-MODEL.md) und Adaptergrenzen in
[`docs/PROVIDER-ADAPTERS.md`](docs/PROVIDER-ADAPTERS.md).

<a id="sec-11"></a><a id="resolution-als-soll-evidenz"></a>
## Resolution als Soll-Evidenz

Eine gespeicherte `system-explorer.resolution.v1`-Ausgabe kann direkt als
Soll-Evidenz importiert werden:

`ellmos.system.v1` darf gepinnte `subsystem_refs` komponieren. Der Resolver
validiert deren Rolle und Profil, weist Pfad-/Identitätszyklen ab und behält
jedes Kind als unabhängig gehashte verschachtelte Resolution; Kind-Bundles
und -Funktionen werden niemals in das Elternsystem abgeflacht. Identische
System-/Instanzausgabe-Bindungen werden dedupliziert, während
widersprüchliche Policies für dasselbe Ziel fail-closed abgewiesen werden.
Solange keine bereichsspezifische Subsystemprojektion existiert, weist der
Resolution-Importer einen nicht-leeren Subsystembaum explizit ab, statt ihn
stillschweigend zu verwerfen.

Benötigt ein Aufrufer Evidenzen für eine Komponente im Wurzelsystem, bevor
eine Kindprojektion verfügbar ist, dient `--root-only-resolution` als
expliziter Bereichs-Fallback für `import-resolution`, `import-actual-self`,
`import-search-authority` und `search-route`. Er importiert nur
Wurzel-Träger, vermerkt `projection_scope: root-only` sowie die exakte Anzahl
ausgelassener Subsysteme und behandelt Kinder niemals als abwesend oder
verifiziert.

```powershell
system-explorer coverage `
  --config explorer.json `
  --resolution resolved-system.json
```

Alternativ nimmt `desired_resolution_sources` in der Explorer-Konfiguration
einen oder mehrere Resolution-Pfade auf; `coverage` und `ingest` importieren
diese relativ zum Konfigurationsverzeichnis. Scope und `component.ref`
bestimmen eine kollisionssichere gehashte Carrier-ID; beide Klartextwerte
bleiben in den Metadaten erhalten. Nur bekannte aktive `desired_status`-Werte
und deren `provides` erzeugen Soll-Funktionskanten; `unavailable` bleibt als
Carrier-Status sichtbar, liefert aber keine Funktion. `consumes` bleibt
beschreibendes Carrier-Metadatum. `required`, `recommended`, `optional` und
`desired_status` bleiben an den Kanten erhalten. Eine neuere Resolution
derselben Instanz ersetzt ihre ältere aktive Soll-Projektion. Ältere
Generationen werden bei späteren Importen als `stale-ignored` protokolliert
und können den aktiven Zustand nicht zurückrollen; gleiche Generationen mit
abweichendem Content-Hash werden als Konflikt abgewiesen. Parsing,
Source-Hash und Dateimetadaten stammen aus demselben geöffneten
Byte-Snapshot. Statusvalidierung und Projektionsersetzung laufen gemeinsam
innerhalb einer SQLite-`BEGIN IMMEDIATE`-Grenze, sodass parallele Importe
desselben Scopes seriell entschieden werden.

Die Coverage-Ausgabe trennt `discovery_summary` von `desired_summary` und
berichtet mehrere Resolution-Scopes einzeln: Nur `required` zählt als harte
Lücke, während empfohlene und optionale Lücken getrennt sichtbar bleiben.
Mehrere Soll-Provider innerhalb desselben Scopes erscheinen als
`desired_overlap`; dieselben Provider auf unterschiedlichen Hosts werden
nicht zu einem künstlichen Overlap verschmolzen. `assess` und `propose`
wahren diese Scope-Grenze, sodass ein erfüllter Host die Lücke eines anderen
Hosts nicht verdecken kann. Ist-Coverage erfordert zusätzlich einen
typisierten Match von `component_ref` oder `stable_ref`. Ein abweichend
beobachteter Provider auf demselben Host wird als `wrong-provider` und
`carrier-mismatch` ausgewiesen, nicht als Erfüllung der Soll-Funktion. Ein
Fallback, den die Resolution explizit als zweiten Provider ausweist, bleibt
coverage-fähig. Bei hostgebundenen Instanzen zählt nur die explizite
Host-ID; weder der Instanz-Scope noch eine gemeinsame logische System-ID
dürfen mehrere Hosts zugleich bedienen.

Der Scanner propagiert echte Komponentenidentität ohne Namensheuristiken:
Gültige `ellmos.module.v2`-Manifeste liefern exakt `module:<id>`, Skills nur
eine explizit deklarierte `component_ref`. Doppelte Quellbehauptungen sind ein
Fail-Closed-Konflikt; ungetaggte Träger und bloße Namens-, Schreibweisen-,
Pfad-, Tag-, Paket- oder Befehlsähnlichkeit bleiben von Coverage
ausgeschlossen. Softwareressourcen werden nur gebunden, wenn ihre kanonische
Konfigurationsdeklaration ebenfalls als gehashte Evidenz vorliegt.

Der Import schreibt ausschließlich in die lokale Explorer-Evidenzregistry.
Resolutionen mit nicht-leeren `runtime_actions` oder `target_mutations`
werden abgewiesen; weder Quell- noch Zielsystem werden verändert.

<a id="sec-12"></a><a id="explizite-funktions-äquivalenz"></a><a id="explizite-funktions-aequivalenz"></a>
## Explizite Funktions-Äquivalenz

Abweichende Soll- und Ist-Funktions-IDs werden niemals über Namen,
Groß-/Kleinschreibung, Pfade, Tags oder ein ähnlich beschriebenes Ergebnis
gleichgesetzt. Eine positive Zuordnung erfordert stattdessen einen
`system-explorer.function-equivalence.v1`-Vertrag mit:

- typisierter `component_ref`;
- exakten Schema-, Versions- und Content-Hash-Pins für Soll- und Ist-Vertrag;
- typisierter Decision- oder Policy-Authority;
- im Evidence Store bereits vorhandener Decision-/Policy-Evidenz mit
- identischer URI und SHA-256 sowie demselben konkreten `authority_ref`;
- verifiziertem Ist-Träger auf exakt demselben Host;
- positiver nativer Ist-Evidenz mit zulässigem Readback-/Probe-Quelltyp und
  SHA-256. `declared` und `inferred` genügen nicht.

Template-Verträge sind hostneutral; tatsächliche Host-Abweichungen erfordern
einen expliziten `host-override` mit Host-ID und Begründung. Mehrere
zutreffende Authorities für dasselbe Ziel sind ein Konflikt und materialisieren
keine Coverage. Vertrags- oder Scanner-Hashdrift entzieht die Coverage bis zum
erneuten Vorliegen eines Mappings. Die synthetische Kante erbt den nativen
Ist-Status und kann ihn nicht aufwerten; `observed` bleibt daher partielle
Coverage.

Das V4-Inventar ergab 68 eindeutige Soll-Funktions-IDs und 886
Ist-Funktions-IDs ohne exakte Schnittmenge. Dieses Release stellt daher bewusst
nur Registry, Importer und synthetische Tests bereit, aber kein reales
Äquivalenz-Mapping. Reale Paare werden erst nach explizitem
Capability-Vertrag und Decision-/Policy-Provenienz ergänzt.

<a id="sec-13"></a><a id="governance--und-laufzeit-invarianten"></a>
## Governance- & Laufzeit-Invarianten

`system-explorer` unterliegt 10 verbindlichen System- und Betriebsinvarianten:

| ID | Invariante | Beschreibung & Durchsetzung |
|:---|:---|:---|
| **INV-LOCAL-01** | **100% Local-First & Zero Network Egress** | Alle Analysen, Transkript-Parsings und Evidenzspeicherungen laufen rein lokal ab. Der Webserver bindet ausschließlich an `127.0.0.1:8765`. Keine Telemetrie oder externe Datenübertragung. |
| **INV-EVID-02** | **Unveränderliche Evidenz & Inhaltsprüfsummen** | Quelldateien verbleiben an ihrem Ursprung. Die lokale SQLite-Datenbank speichert ausschließlich URIs, Locatoren, Zeitmetadaten und SHA-256-Hashes; Rohdaten und private Prompts werden nicht kopiert. |
| **INV-FAIL-03** | **Fail-Closed-Auflösung & Anti-Drift** | Jede fehlende Authority-Receipt, jeder Hash-Drift, abgelaufene Key-Pins oder unbewiesene Fähigkeiten lösen sofortige Quarantäne / Blockierung aus. Keine Namensheuristiken. |
| **INV-RO-04** | **Read-Only-Governance & Zero Target Mutation** | Das Modul generiert Systemkarten, Analysen und Vorschläge, ohne gescannte Zielsysteme, Repositories oder externe Register zu manipulieren. |
| **INV-NON-05** | **Non-Elevation & Rechtefreie Ausführung** | Läuft vollständig im regulären Benutzerkontext (RunAsInvoker) ohne administrative oder Root-Rechte. |
| **INV-SCOP-06** | **Strikte Scope- & Host-Isolation** | Instanzen und Funktionsträger auf unterschiedlichen physischen Rechnern (`WORKSTATION-LG`, `ASUS-GEI`) werden strikt getrennt gehalten. Keine Verschmelzung über Host-Grenzen. |
| **INV-ED25519-07** | **Kryptographische Belegintegrität** | Actual-Self- und Search-Authority-Belege erfordern gültige Ed25519-Signaturen, validiert gegen lokale inhaltgehashte Trust-Stores mit SHA-256-Schlüssel-Pinning. |
| **INV-TIME-08** | **Begrenzte Scanzeit & Transaktionaler Rollback** | Scans unterliegen konfigurierbaren Fristen (Standard 300s). Root-Scans laufen in atomaren Transaktionen; Abbrüche rollen offene Wurzel-Transaktionen sauber zurück. |
| **INV-CROSS-09** | **Plattformparität & Multi-Host-Sync-Resilienz** | Dateipfade und Manifestreferenzen sind über Windows, Linux und macOS normalisiert. Schutz vor Cloud-Sync-Konfliktdateien und Multi-Agent-Sperren. |
| **INV-SLA-10** | **48h Sicherheitsreaktion & 5-Tage-Triage-SLA** | Sicherheitsmeldungen werden innerhalb von 48 Stunden bestätigt und innerhalb von 5 Werktagen formell bewertet, flankiert von koordinierter Offenlegung. |

<a id="sec-14"></a><a id="bundles--partner"></a>
## Bundles & Partner

`system-explorer` bleibt für sich allein nutzbar. In einer V4-Komposition ist
es der erforderliche Discovery-, Mapping- und Coverage-Prüfer für das
`ellmos-core-discovery-bundle`. Direkte Partner sind `ellmos-core` als
Orchestrierungsaufrufer sowie als empfohlener Komponenten-Resolver und
Semantic-Routing-Partner.

Dasselbe Modul ist der konkrete, lesende Provider für die Kompositionsrolle
`module:software-endpoint-registry`: Die eigene CLI-Projektion materialisiert den
bereits belegten Software-Ressourcengraphen, ohne eine zweite Registry-Autorität
zu erzeugen.

Das Modul kann zudem an zwei Grenzen lesend unterstützen:

- `ellmos-governance-assurance-bundle`: optionales Mapping von
  Entscheidungsdokumenten, Policies und Referenzen. Entscheidungen und
  Policies verbleiben bei ihren Domänenautoritäten.
- `ellmos-sync-federation-bundle`: empfohlene cloud-sichere Kartenprojektion.
  Föderation und Transfer verbleiben bei ihren designierten Trägern.

MCP-Server wie ControlCenter sind Zugangsflächen, keine Funktionseigentümer
dieses Moduls. Verbindliche Zugehörigkeiten, Versionen, Profile und private
Kompositionsrezepte stehen ausschließlich im jeweiligen Bundle-Manifest; diese
öffentliche Übersicht ist nur ein sicherer Einstiegshelfer.

### Geplante optionale Integrationen (Roadmap)

Drei perspektivische optionale Schnittstellen besitzen derzeit noch keinen katalogisierten Modul-Provider in `ellmos-module.v2.json` und werden daher hier als Roadmap-Abgrenzung statt als aktive `optional`-Manifest-Abhängigkeiten geführt:

- `controlcenter.context` — geplante lesende Kontextprojektion aus `ellmos-controlcenter-mcp` (derzeit MCP-Zugangsfläche statt `v2`-Modul-Provider).
- `byum.prompt-evidence` — geplanter redigierter Prompt-Evidenz-Handoff aus `build-your-users-mind`, sobald dieser als typisierte Modulfähigkeit exponiert wird.
- `apiprober.passive-export` — geplanter passiver Endpoint-Export-Import aus `ApiProber` als Ergänzung zum lokalen `api-prober.evidence-adapter`.

<a id="sec-15"></a><a id="ökosystem--geschwisterwerkzeuge"></a><a id="oekosystem--geschwisterwerkzeuge"></a>
## Ökosystem & Geschwisterwerkzeuge

`system-explorer` ist Teil des [`ellmos-ai`](https://github.com/ellmos-ai)-Ökosystems unter dem Dach von [`open-bricks`](https://github.com/open-bricks):

| Werkzeug | Schwerpunkt & Zweck |
|----------|---------------------|
| [`policy-registry`](https://github.com/ellmos-ai/policy-registry) | Kanonische Policy-Verwaltung & Evaluationsverträge |
| [`sqlite-transit-sync`](https://github.com/ellmos-ai/sqlite-transit-sync) | SQLite-Replikation & Delta-Synchronisationsbrücke |
| [`coma`](https://github.com/ellmos-ai/coma) | Kontextmanager & semantischer Router für LLM-Agenten |
| [`automation-master`](https://github.com/ellmos-ai/automation-master) | Enterprise Automatisierungs-Orchestrierung & Scheduling |
| [`ellmos-delegation-authority`](https://github.com/ellmos-ai/ellmos-delegation-authority) | Fail-Closed signierte Delegations- & Beweissicherungs-Autorität |
| [`ellmos-controlcenter-mcp`](https://github.com/ellmos-ai/ellmos-controlcenter-mcp) | Zentraler MCP-Steuerungs-Hub für Tools, Profile & Entscheidungen |
| [`ellmos-filecommander-mcp`](https://github.com/ellmos-ai/ellmos-filecommander-mcp) | Hochperformanter Dateisystem-Manipulations-MCP-Server |
| [`ellmos-codecommander-mcp`](https://github.com/ellmos-ai/ellmos-codecommander-mcp) | Code-Intelligenz, AST-Refactoring & Struktur-Edit-MCP-Server |
| [`n8n-manager-mcp`](https://github.com/ellmos-ai/n8n-manager-mcp) | Visuelle Workflow-Automation & Node-Konfigurations-MCP-Server |
| [`lock-master`](https://github.com/ellmos-ai/lock-master) | Prozessübergreifendes atomares Lock-Management & Ressourcen-Leasing |
| [`ticket-master`](https://github.com/ellmos-ai/ticket-master) | Deterministisches Aufgaben-Tracking & atomares Ticket-Ledger |
| [`clutch`](https://github.com/ellmos-ai/clutch) | Transaktionales Git-Zustandsmanagement & atomare Branch-Operationen |
| [`DevCenter`](https://github.com/dev-bricks/DevCenter) | Entwickler-Arbeitsplatz-Hub & Werkzeug-Registry |
| [`CodeBox`](https://github.com/dev-bricks/CodeBox) | Isolierte Code-Ausführung & Test-Harness |
| [`MethodenAnalyser`](https://github.com/dev-bricks/MethodenAnalyser) | Code-Komplexitäts- & Methoden-Struktur-Analyse |
| [`CleanMarkdown`](https://github.com/doc-bricks/CleanMarkdown) | Deterministische Markdown-Formatierungs- & Linting-Engine |
| [`PDFtoPDFocr`](https://github.com/doc-bricks/PDFtoPDFocr) | Local-First durchsuchbare PDF-OCR & Textextraktion |
| [`open-bricks`](https://github.com/open-bricks) | Dachorganisation für souveräne Desktop- & Entwickler-Werkzeuge |

<a id="sec-16"></a><a id="tests-verifikation--qualitaetssicherung"></a>
## Tests, Verifikation & Qualitätssicherung

`system-explorer` erzwingt lückenlose Qualitätssicherung durch automatisierte Testsuiten, striktes Linting, Bytecode-Kompilierung und Vertragstests:

- **Pytest-Suite**: 256 Tests (zuzüglich 26 Subtests) mit am Repository verankerter Temp-Basis (`conftest.py`) und 100% Erfolgsquote.
- **Ruff AST Linter**: Vollständige Konformität mit PEP 8 und modernen Python 3.10+ Lint-Standards (`ruff check src tests`).
- **Python Bytecode-Kompilierung**: Verifiziert über alle Quellbäume (`python -m compileall -q src tests`).
- **Vertrags- & Metadaten-Invarianten**: Validiert in `tests/test_metadata.py` und `tests/test_versioning.py`.

```powershell
pytest -ra -v
ruff check src tests
python -m compileall -q src tests
```

<a id="sec-17"></a><a id="drittanbieter-lizenzen--level-1-sbom"></a><a id="drittanbieter-lizenzen--transparenz"></a>
## Drittanbieter-Lizenzen & Level 1 SBOM

`system-explorer` gewährleistet lückenlose Open-Source-Compliance und transparente Abhängigkeitsverwaltung:

- **100% Permissiver Open-Source-Stack**: Sämtliche direkten Laufzeitabhängigkeiten (`cryptography`, Python-Standardbibliothek) sowie Entwicklungswerkzeuge (`pytest`, `ruff`, `build`, `jsonschema`) unterliegen permissiven Lizenzen (MIT, Apache-2.0, BSD-3-Clause, PSFL).
- **Kein restriktives Copyleft**: Weder GPL-, AGPL- noch proprietäre kommerzielle Module sind erforderlich oder gebündelt.
- **Local-First & Unprivilegiert**: Läuft unter `RunAsInvoker` ohne ausgehende Netzwerkverbindungen und bindet das lokale Web-Dashboard ausschließlich an `127.0.0.1:8765`.
- **Level 1 SBOM Inventar**: Eine detaillierte Aufstellung aller Pakete, Upstream-Links, Invarianten-Kreuzreferenzmatrix (`INV-LOCAL-01` bis `INV-SLA-10`) und Volltexte befindet sich in [`THIRD_PARTY_LICENSES.md`](THIRD_PARTY_LICENSES.md), im Plain-Text-Begleitdokument [`THIRD_PARTY_LICENSES.txt`](THIRD_PARTY_LICENSES.txt) sowie [`NOTICE`](NOTICE).

<a id="sec-18"></a><a id="gesetzlicher-haftungsausschluss--reaktions-sla"></a><a id="haftungsausschluss"></a>
## Gesetzlicher Haftungsausschluss & Reaktions-SLA (§ 521 BGB)

### 48-Stunden-Sicherheitsreaktions-SLA
Gemäß `INV-SLA-10` werden Sicherheitsmeldungen innerhalb von 48 Stunden bestätigt und innerhalb von 5 Werktagen formell bewertet:
- **Sicherheitskontakte**: `security@ellmos.ai`, `security@open-bricks.org`, `support@lukasgeiger.com`
- **Koordinierte Offenlegung**: Einreichung über GitHub Security Advisories oder direkte PGP-verschlüsselte Sicherheitskontakte.

### Haftungsausschluss / German Statutory Disclaimer (§ 521 BGB)
Die Bereitstellung dieser Software erfolgt unentgeltlich im Rahmen eines Gefälligkeitsverhältnisses. Gemäß § 521 BGB haftet der Urheber ausschließlich für Vorsatz und grobe Fahrlässigkeit. Jegliche Haftung für leichte Fahrlässigkeit, Folgeschäden sowie Datenverlust im Zusammenhang mit dem Betrieb oder der Auswertung von Systemkarten ist ausgeschlossen.

---

*Idee & Abnahme: Geiger · Textassistenz: LLM-gestützt · Grafik: SVG-generiert & UI-Screenshot*
