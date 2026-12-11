# Fit-4-Life Club Management Database

A relational database for a fictional multi-location fitness club company. It covers clubs and facilities, memberships and pricing, turnstile check-ins, staff and trainer mentoring, group classes, personal training, locker rentals, pro-shop house tabs, and a line-itemed monthly billing ledger with payments.

Built as the semester team project for **CSE 3241 (Database Systems) at The Ohio State University**. It went from a business requirements document through conceptual modeling, relational mapping, normalization, and a working SQLite database with test data.

![ER diagram](docs/erd.png)

## Highlights
- **Conceptual model**: EER diagram in Chen (min,max) notation. It has 24 entities (including weak entities and two specializations) and 38 relationships. Source file: [`design/erd.drawio`](design/erd.drawio).
- **Relational schema**: 29 SQLite `STRICT` tables, all in generalized third normal form, with every table traceable back to an entity or relationship ([`design/relational_mapping.txt`](design/relational_mapping.txt)).
- **Business rules enforced in the schema**, not left to application code:
  - Composite foreign keys ensure a member's tier is priced at their home club, and that auto-pay uses one of the member's own saved methods.
  - Partial unique indexes allow only one active locker rental per member and per locker.
  - CHECK constraints require cash payments to record the employee who processed them, and require every invoice line to name exactly one source.
- **Billing ledger**: monthly invoices itemize dues, prorated locker fees, completed training sessions, and pro-shop purchases at the price paid. Payments can cover several invoices, or pay one invoice in installments.
- **Reproducible test data**: a deterministic Python generator ([`scripts/generate_test_data.py`](scripts/generate_test_data.py)) produces realistic data for 10 clubs in 3 states. It includes failed, pending and installment payments, locker switches, a retired class, and new members with no bills yet.
- **Reporting views**: `CLUB_VIEW` (members per tier and pro-shop status), `LOCKER_VIEW` (availability), `SCHEDULE_VIEW` (class sessions by date with registration counts).

## Try it
Requires the `sqlite3` command-line tool.

```bash
sqlite3 ffl.db < sql/insert-data.sql      # builds schema + data (a prebuilt ffl.db is included)
sqlite3 -header -column ffl.db "SELECT * FROM CLUB_VIEW;"
```

Outstanding balance per member:

```sql
SELECT m.full_name,
       ROUND(SUM(f.total_balance) - IFNULL((SELECT SUM(a.amount_applied)
                                            FROM APPLIES_TO a
                                            JOIN PAYMENT_TRANSACTION p USING (transaction_id)
                                            WHERE p.member_id = m.member_id AND p.status = 'Success'), 0), 2) AS balance_due
FROM MEMBER m
JOIN FEE_ASSESSMENT f ON f.member_id = m.member_id
GROUP BY m.member_id
HAVING balance_due > 0
ORDER BY balance_due DESC;
```

## Repository layout
| Path | Contents |
|---|---|
| `design/` | Entity and relationship lists, relational mapping, ER diagram (draw.io) |
| `sql/create-tables.sql` | Schema: tables, constraints, indexes, views |
| `sql/insert-data.sql` | Self-contained script: creates the schema if needed and loads all test data |
| `scripts/generate_test_data.py` | Generates `insert-data.sql` (`python3 scripts/generate_test_data.py sql/create-tables.sql sql/insert-data.sql`) |
| `docs/DESIGN_NOTES.md` | Normalization decisions and entity-to-table traceability |
| `ffl.db` | Prebuilt SQLite database |

## Tech
SQLite 3 (STRICT tables, partial indexes, deferrable foreign keys), SQL, Python, draw.io.
