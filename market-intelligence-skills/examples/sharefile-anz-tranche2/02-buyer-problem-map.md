# 02 Buyer problem map (Customer Intelligence)

**Coverage note:** the public buyer-voice sweep (Reddit, forums) did not run when the ANZ
report was built, and no interviews exist yet. Problems below rest on regulation and trade
sources (E2) or are hypotheses (E4). The validation plan at the end moves them up.

## Buying group (small and mid-size accounting practice)
- **Economic buyer:** practice principal or managing partner.
- **Champion:** practice manager or the newly appointed AML compliance officer (a Tranche 2 requirement).
- **Users:** accountants and admin staff who chase client documents.
- **Approver:** outsourced IT or the Microsoft partner who runs their tenant.
- **External party:** the client, who must upload identity documents without friction.

## Problems

| ID | Problem in buyer terms | Trigger | Today's workaround | Cost | Evidence |
|---|---|---|---|---|---|
| P-1 | "We now have to collect and keep ID and source-of-funds documents for in-scope clients, and prove we did it." | Tranche 2 from 1 Jul 2026 (S-aml-ctf-tranche-2) | Email attachments, scans saved to shared drives | Staff time per client; audit exposure if records are incomplete | E2 for the obligation ([LexisNexis](https://www.lexisnexis.com/blogs/en-au/insights/austraia-aml-ctf-regime-whats-changed-and-whats-coming-in-2026)); E4 for the workaround |
| P-2 | "Clients' passports and licences sit in our inboxes; if we are breached, that is the worst data to lose." | OAIC breach figures (S-oaic-ndb-h1-2026) | Delete by hand, or keep everything | Breach notification, reputational damage | E1 for the breach trend ([OAIC](https://www.oaic.gov.au/news/media-centre/large-scale-data-breaches-on-the-rise,-latest-oaic-statistics-reveal)); E4 for the buyer view |
| P-3 | "Chasing clients for documents takes days, and tax season makes it worse." | Tax season July to October | Repeated emails and calls | Lost billable time | E4 (vendor content suggests it, not buyer voice) |
| P-4 | "Our compliance officer can't see who sent what, or when." | Compliance officer appointment under Tranche 2 | Spreadsheets | Weak audit trail | E4 |
| P-5 | "We already pay for Microsoft 365 and our practice software has a portal; why another tool?" | Any new purchase | Use what they own | Objection, not a problem; passed to agent 3 | E2 ([Wolters Kluwer AU](https://www.wolterskluwer.com/en-au/expert-insights/client-portal-critical-tax-time); [TaxDome AU](https://taxdome.com/en-au/secure-file-sharing)) |

**Ranking:** P-1 (urgent, everyone in scope), P-2 (approver cares most), P-4 (champion),
P-3 (strong but seasonal). P-5 is the main objection.

## Validation plan
- Eight 30-minute interviews with Australian practice managers and AML compliance officers, using `skills/customer-intelligence/references/interview-guide.md`. Goal: P-1 to P-4 at E3.
- Run `voice-of-market` on r/Accounting, r/taxpros and r/auslaw for "AML", "Tranche 2", "client ID" and "document request". Goal: themes with thread counts.
- Ask Dicker Data and two partners which tools their accounting customers use today for client ID collection.
