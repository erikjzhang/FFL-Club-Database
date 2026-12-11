# FFL Final Submission: Notes

## Rebuilding database.db
`sqlite3 database.db < insert-data.sql` builds it from an empty file. insert-data.sql creates any missing tables, indexes and views (`IF NOT EXISTS`) and then inserts the data, so it also works after `create-tables.sql` has already been run. Both orders give an identical `database.db`. Test data is set as of 2026-12-11.

## Changes since PC2 (from the 3NF check)
- **PRO_SHOP, EMERGENCY_CONTACT**: these are weak entities with a 1:1 identifying relationship, so the owner's key alone is the key. In PC2 the composite key was not minimal, which left `club_id -> store_name` as a partial dependency in STOCKS and a transitive one in TAB_PURCHASE. `store_name` and `contact_name` are now non-key attributes.
- **BANK** is a new entity with the new relationship HELD_AT. `routing_number -> bank_name` was a transitive dependency in ACH_ACCOUNT.
- **PAYMENT_TRANSACTION.method_type** is removed because it is determined by `method_id`. It is derived as `CASE WHEN method_id IS NULL THEN 'Cash' ELSE PAYMENT_METHOD.method_type END`.
- **CLUB** address is now `street_address, city, state`, so clubs can be grouped by city and state. There is no ZIP column, so there is no ZIP -> city dependency.

After these changes, all 29 tables are in generalized 3NF. In every nontrivial FD the left side is a superkey: the primary key, or a UNIQUE candidate key such as `CLUB.gm_employee_id`. Stored history values (`INCLUDES.unit_price`, `LOCKER_RENTAL.monthly_rate`, line-item amounts) are the price at the time of the event, not a copy of the current price.

## Traceability
- Each entity maps to the table of the same name.
- Each M:N relationship maps to a table named after it: PRICING, REGISTERS_FOR, STOCKS, INCLUDES, APPLIES_TO.
- Each 1:1 or 1:N relationship maps to a foreign key:
  - CLUB.gm_employee_id: MANAGES
  - STAFF.home_club_id: STAFF_HOME_CLUB
  - SHIFT.club_id: SHIFT_LOCATION
  - TRAINER.mentor_employee_id: MENTORS
  - MEMBER.home_club_id / tier_code / autopay_method_id: MEMBER_HOME_CLUB / SUBSCRIBES_TO / HAS_AUTOPAY
  - CHECK_IN.club_id: CHECK_IN_LOCATION
  - TRAINING_SESSION.member_id / trainer_employee_id: BOOKS / LEADS
  - CLASS_SESSION.catalog_code / (club_id, area_code) / trainer_employee_id: SCHEDULES / HOSTS / INSTRUCTS
  - LOCKER_RENTAL.member_id / (club_id, locker_number): HOLDS_RENTAL / RENTAL_OF
  - TAB_PURCHASE.member_id / club_id: CHARGES / SELLS_AT
  - FEE_ASSESSMENT.member_id: RECEIVES
  - ASSESSMENT_LINE_ITEM.rental_id / training_session_id / tab_purchase_id: BILLS_RENTAL / BILLS_SESSION / BILLS_TAB
  - PAYMENT_METHOD.saved_by_member_id: SAVES
  - ACH_ACCOUNT.routing_number: HELD_AT
  - PAYMENT_TRANSACTION.member_id / method_id / processed_by_employee_id: MAKES_PAYMENT / FUNDS / PROCESSES
- Identifying relationships map to the owner key inside the weak entity's key. Subclasses (TRAINER, CREDIT_CARD, ACH_ACCOUNT) use mapping option 8A.

## Model notes (moved out of the .txt files)
- For a weak entity, `[pk]` in entities.txt marks the partial key.
- Relationship attributes:
  - PRICING: monthly_base_fee
  - REGISTERS_FOR: registration_timestamp, attendance_status
  - STOCKS: quantity_on_hand
  - INCLUDES: quantity, unit_price
  - APPLIES_TO: amount_applied
- Business rules enforced in the DDL:
  - A member's tier must be priced at their home club. Composite FK to PRICING.
  - The auto-pay method must be one of the member's own saved methods. Composite FK `MEMBER.(autopay_method_id, member_id)`, which is why `member_id` is also part of a foreign key.
  - At most one active locker rental per member and per locker. Partial unique indexes, where `end_date IS NULL` means active.
  - A cash payment (no method) must record the staff member who processed it.
  - Each invoice line names exactly one source that matches its charge type.
- A transient payment method is a PAYMENT_METHOD row with `saved_by_member_id` NULL.
- Class capacity (registrations limited by the room's occupancy) needs a trigger, so it is left to the application.

## Views
- **CLUB_VIEW**: one row per club with id, name, address, `PRO-SHOP`/`NO_PRO_SHOP`, and member counts by home club for each tier (BASIC, SIGNATURE, EXECUTIVE) plus a total.
- **LOCKER_VIEW**: every locker with its club id and name, and `RENTED` if it has an active rental, otherwise `AVAILABLE`.
- **SCHEDULE_VIEW**: class sessions ordered by date, with club id and name, class name, times, and registered members. The count excludes canceled registrations.
