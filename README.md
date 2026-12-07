<div align="center">

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img src="assets/banner-light.svg" alt="Hensley Omondi, DevOps and cloud engineer. Career pipeline: accountant 2021, software engineer 2022, CTO of Unda Bet 2025, now DevOps and cloud." width="100%">
</picture>

[![Portfolio](https://img.shields.io/badge/portfolio-my--cv--nine--smoky.vercel.app-3f51d1?style=for-the-badge)](https://my-cv-nine-smoky.vercel.app/)
[![Email](https://img.shields.io/badge/email-Hensleyomondi%40gmail.com-0f8f5c?style=for-the-badge&logo=gmail&logoColor=white)](mailto:Hensleyomondi@gmail.com)
[![Location](https://img.shields.io/badge/based%20in-Toronto-b86e00?style=for-the-badge)](https://my-cv-nine-smoky.vercel.app/)

</div>

> [!NOTE]
> **I'm looking for DevOps and cloud engineer roles in Toronto.** I run production infrastructure for a licensed betting platform today, and I'm moving that experience onto AWS, Terraform and Kubernetes.

## Who I am

I started as an accountant in Nairobi, reconciling M-Pesa and bank statements every day and filing VAT. That taught me to care about every shilling matching to the cent. I taught myself to code, moved into software engineering, and now lead engineering at **Unda Bet**, a sportsbook where money movement has to be exact and the site has to stay up.

```text
$ whoami
hensley  # CTO at Unda Bet, self-taught, CPA sections 1 to 5

$ cat focus.txt
ship fast, deploy safely, make failures boring

$ git log --oneline --author=hensley | head -3
CI pipeline with 6 jobs gating every release
Docker builds that run the same on a laptop and in production
Wallet ledger changes that cannot lose or duplicate money
```

## Unda Bet in numbers

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/figures-dark.svg">
  <img src="assets/figures-light.svg" alt="17,000 users served, 40 to 50 bets per day, 4 developers led, 6 CI pipeline jobs, 49 database models, 18 migrations." width="100%">
</picture>

## What I've built

<table>
<tr>
<td width="50%"><a href="https://my-cv-nine-smoky.vercel.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-unda-bet-dark.svg"><img src="assets/card-unda-bet-light.svg" alt="Unda Bet: sportsbook and casino platform for the regulated Kenyan market." width="100%"></picture></a></td>
<td width="50%"><a href="https://github.com/swayhensley/sherehe-app"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-sherehe-dark.svg"><img src="assets/card-sherehe-light.svg" alt="Sherehe SafeRide: vetted drivers take patrons home in their own car." width="100%"></picture></a></td>
</tr>
<tr>
<td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-maczenfit-dark.svg"><img src="assets/card-maczenfit-light.svg" alt="MaczenFit: athletic wear store with webhook-confirmed payments." width="100%"></picture></td>
<td width="50%"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/card-nafuu-dark.svg"><img src="assets/card-nafuu-light.svg" alt="Nafuu by M&T Health: online appointments, prescriptions and payments." width="100%"></picture></td>
</tr>
</table>

Unda Bet's code is private, so I can walk through the architecture in an interview. The [portfolio site](https://my-cv-nine-smoky.vercel.app/) has the full list, including Prop Manager, Beyond Tours and ScalperBot.

## My stack

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/stack-dark.svg">
  <img src="assets/stack-light.svg" alt="Build: TypeScript, Python, Node.js, React, Next.js, Expo, Tailwind, Django, FastAPI, Fastify, Vite. Data: PostgreSQL, Redis, MongoDB, Prisma, Supabase, Firebase. Test: Playwright, Jest, Vitest. Ship and run: GitHub Actions, Docker, Vercel, DigitalOcean, Render, Linux, Git, Turborepo, pnpm. Learning now: AWS, Terraform, Kubernetes." width="100%">
</picture>

## How I work

- **Money first.** Every balance change goes through a ledger, so totals always reconcile. My accounting years shaped this.
- **Pipelines gate everything.** Lint, type checks, tests and builds run on every change before anything reaches production.
- **Same build everywhere.** Docker keeps a laptop, CI and the server identical.
- **Security is part of the work.** I audit my own projects, fix what I find and rotate secrets.

## What I'm building next

I'm working through six AWS projects, in public, and each one will get its own repository with a write-up.

```mermaid
flowchart LR
  A[Landing zone<br/>multi-account AWS] --> B[Multi-region<br/>disaster recovery]
  B --> C[Event-driven<br/>serverless]
  C --> D[EKS with<br/>GitOps]
  D --> E[Zero-trust<br/>compliance as code]
  E --> F[FinOps<br/>cost engine]
```

| Project | Focus | Status |
| --- | --- | --- |
| Landing zone | AWS accounts, SSO, guardrails, Terraform | Planned |
| Disaster recovery | Failover across two regions | Planned |
| Event-driven serverless | Lambda, queues, retries | Planned |
| EKS and GitOps | Kubernetes with Git as the source of truth | Planned |
| Zero-trust and compliance | Policy as code, audit trails | Planned |
| FinOps engine | Cost tracking and alerts | Planned |

## Credentials

- Cloud Architecture and Administration, Seneca Polytechnic
- AWS Cloud Solutions Architect
- CPA, sections 1 to 5
- Accounting Technicians Diploma (KASNEB)
- edX CS50
- Claude Code 101 (Claude Academy)

## Say hello

If you're hiring for DevOps or cloud work in Toronto, email **Hensleyomondi@gmail.com** or open the [portfolio](https://my-cv-nine-smoky.vercel.app/) for my resume.
