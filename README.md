<p><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/hero-dark.svg"><img src="./assets/hero-light.svg" alt="Shiro Yaksha. Sudharsan B, infrastructure engineer, Chennai." width="100%"></picture></p>

I build self-hosted infrastructure: Linux servers, Docker stacks, and the Python that moves messy data into them. I'm looking for DevOps, cloud or infrastructure work in Chennai or remote.

[Portfolio](http://shiroyaksha.me) · [LinkedIn](https://www.linkedin.com/in/sudharsan-b-a115a832b) · [Email](mailto:sudharsanmythili@gmail.com)

## An IT platform built from a bare server

A construction company with about 470 employees and 40+ sites needed HR, asset tracking and team chat on hardware it owned. I built it as a freelancer in 2026.

<p><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/platform-dark.svg"><img src="./assets/platform-light.svg" alt="Architecture: IT admins, HR staff and a tablet connect through Tailscale to one Ubuntu server. Coolify runs Traefik, Snipe-IT, the asset intake page and a dashboard. A Docker Compose stack runs Frappe HR, Raven, MariaDB and Redis." width="100%"></picture></p>

- **Frappe HR / ERPNext** runs in Docker Compose from an image I build myself, with build secrets kept out of the layers.
- **A bad import got repaired:** 1,171 employee rows held 703 duplicates. The clean set is 468.
- **The asset register** came from a 175-response survey: 162 devices and 483 users in Snipe-IT.
- **Asset labels** print from live Snipe-IT data with a Python script.
- **A security audit** of the server produced 35 findings and a phased fix plan.

The client's name and code are private, but I'm happy to talk through the design.

## Projects

- **[Billing Management System](https://github.com/Shiro-yaksha20/Billing-Management-System):** desktop billing app used by a live client. GST, PDF receipts, WhatsApp delivery and encrypted backups, with 354 tests and CI. Python, PyQt6, SQLAlchemy.
- **[IT Asset Tracking System](https://github.com/Shiro-yaksha20/It-Asset-Tracking-System):** seven Google Forms feeding one sheet, with full change and repair history. Google Apps Script.
- **[Asset Label Generator](https://github.com/Shiro-yaksha20/Asset-Label-Generator):** turns a CSV or Excel list into printable QR label sheets, entirely in the browser. JavaScript.
- **[SystemCleaner](https://github.com/Shiro-yaksha20/system-cleaner):** Windows disk cleanup, hardware monitoring and an uninstaller that finds leftovers. C#, .NET 9, WPF.

## Tools

- **Infrastructure:** Linux (Ubuntu Server), Docker and Compose, LVM, Traefik, Coolify, Tailscale, UFW, cron
- **Languages:** Python, Bash, SQL, JavaScript, C#, PHP
- **Platforms and data:** Frappe/ERPNext, Snipe-IT, MariaDB, MySQL, PostgreSQL, Redis, REST APIs
- **Delivery:** Git, GitHub Actions, pytest, AI coding assistants (Claude Code, Codex)
