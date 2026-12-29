# Shiro Yaksha

I'm Sudharsan B, an infrastructure engineer in Chennai. I build self-hosted systems: Linux servers, Docker stacks, and the Python that moves messy data into them. I'm looking for DevOps, cloud or infrastructure work in Chennai or remote.

[Portfolio](http://shiroyaksha.me) · [LinkedIn](https://www.linkedin.com/in/sudharsan-b-a115a832b) · [Email](mailto:sudharsanmythili@gmail.com)

<p><img src="./assets/night.svg" width="417" alt="夜, night. A chart of my public commits by hour, noon to noon in Chennai time."> <img src="./assets/fork.svg" width="417" alt="叉, fork. A branch for each public project, starting on the day of its first commit."></p>

夜叉 is Yaksha. Read one character at a time, it says night, then fork. Both pictures redraw themselves every day from my public commits.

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

<p><a href="https://github.com/Shiro-yaksha20/Billing-Management-System"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/billing-dark.svg"><img src="./assets/billing-light.svg" width="417" alt="Billing Management System: GST bills, PDF receipts and WhatsApp delivery, in use at a salon. 354 tests. Python, PyQt6, SQLAlchemy."></picture></a> <a href="https://github.com/Shiro-yaksha20/Asset-Label-Generator"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/labels-dark.svg"><img src="./assets/labels-light.svg" width="417" alt="Asset Label Generator: a spreadsheet in, printable QR labels out, all in the browser. JavaScript."></picture></a></p>
<p><a href="https://github.com/Shiro-yaksha20/It-Asset-Tracking-System"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/tracking-dark.svg"><img src="./assets/tracking-light.svg" width="417" alt="IT Asset Tracking System: seven Google Forms feed one sheet, with full change history. Google Apps Script."></picture></a> <a href="https://github.com/Shiro-yaksha20/system-cleaner"><picture><source media="(prefers-color-scheme: dark)" srcset="./assets/cleaner-dark.svg"><img src="./assets/cleaner-light.svg" width="417" alt="SystemCleaner: clears disk space on Windows and finds what uninstallers leave. C#, .NET 9, WPF."></picture></a></p>

The label in the second card is real: scan it and it opens that project.

## Tools

- **Infrastructure:** Linux (Ubuntu Server), Docker and Compose, LVM, Traefik, Coolify, Tailscale, UFW, cron
- **Languages:** Python, Bash, SQL, JavaScript, C#, PHP
- **Platforms and data:** Frappe/ERPNext, Snipe-IT, MariaDB, MySQL, PostgreSQL, Redis, REST APIs
- **Delivery:** Git, GitHub Actions, pytest, AI coding assistants (Claude Code, Codex)
