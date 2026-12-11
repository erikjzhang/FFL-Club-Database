PRAGMA foreign_keys = ON;

CREATE TABLE CLUB (
    club_id             INTEGER NOT NULL,
    location_name       TEXT    NOT NULL,
    street_address      TEXT    NOT NULL,
    city                TEXT    NOT NULL,
    state               TEXT    NOT NULL,
    phone_number        TEXT    NOT NULL,
    opening_date        TEXT    NOT NULL,
    locker_base_rate    REAL    NOT NULL,
    gm_employee_id      INTEGER NOT NULL,
    PRIMARY KEY (club_id),
    UNIQUE (gm_employee_id),
    FOREIGN KEY (gm_employee_id) REFERENCES STAFF(employee_id)
        DEFERRABLE INITIALLY DEFERRED
) STRICT;

CREATE TABLE STAFF (
    employee_id         INTEGER NOT NULL,
    full_name           TEXT    NOT NULL,
    hire_date           TEXT    NOT NULL,
    pay_rate            REAL    NOT NULL,
    pay_type            TEXT    NOT NULL CHECK (pay_type IN ('Hourly', 'Salary')),
    primary_role        TEXT    NOT NULL,
    home_club_id        INTEGER NOT NULL,
    PRIMARY KEY (employee_id),
    FOREIGN KEY (home_club_id) REFERENCES CLUB(club_id)
) STRICT;

CREATE TABLE SHIFT (
    employee_id         INTEGER NOT NULL,
    shift_start         TEXT    NOT NULL,
    shift_end           TEXT    NOT NULL,
    club_id             INTEGER NOT NULL,
    PRIMARY KEY (employee_id, shift_start),
    FOREIGN KEY (employee_id) REFERENCES STAFF(employee_id) ON DELETE CASCADE,
    FOREIGN KEY (club_id) REFERENCES CLUB(club_id)
) STRICT;

CREATE TABLE TRAINER (
    employee_id         INTEGER NOT NULL,
    specialty           TEXT    NOT NULL,
    bio                 TEXT    NOT NULL,
    mentor_employee_id  INTEGER,
    PRIMARY KEY (employee_id),
    CHECK (mentor_employee_id <> employee_id),
    FOREIGN KEY (employee_id) REFERENCES STAFF(employee_id) ON DELETE CASCADE,
    FOREIGN KEY (mentor_employee_id) REFERENCES TRAINER(employee_id)
) STRICT;

CREATE TABLE FACILITY_AREA (
    club_id             INTEGER NOT NULL,
    area_code           TEXT    NOT NULL,
    area_name           TEXT    NOT NULL,
    occupancy_limit     INTEGER NOT NULL,
    PRIMARY KEY (club_id, area_code),
    FOREIGN KEY (club_id) REFERENCES CLUB(club_id) ON DELETE CASCADE
) STRICT;

CREATE TABLE MEMBERSHIP_TIER (
    tier_code            TEXT    NOT NULL,
    display_name         TEXT    NOT NULL,
    guest_pass_allowance INTEGER NOT NULL,
    PRIMARY KEY (tier_code)
) STRICT;

CREATE TABLE PRICING (
    tier_code           TEXT    NOT NULL,
    club_id             INTEGER NOT NULL,
    monthly_base_fee    REAL    NOT NULL,
    PRIMARY KEY (tier_code, club_id),
    FOREIGN KEY (tier_code) REFERENCES MEMBERSHIP_TIER(tier_code),
    FOREIGN KEY (club_id) REFERENCES CLUB(club_id)
) STRICT;

CREATE TABLE MEMBER (
    member_id           INTEGER NOT NULL,
    full_name           TEXT    NOT NULL,
    email               TEXT    NOT NULL,
    phone               TEXT    NOT NULL,
    dob                 TEXT    NOT NULL,
    enrollment_date     TEXT    NOT NULL,
    home_club_id        INTEGER NOT NULL,
    tier_code           TEXT    NOT NULL,
    autopay_method_id   INTEGER,
    PRIMARY KEY (member_id),
    UNIQUE (autopay_method_id),
    FOREIGN KEY (home_club_id) REFERENCES CLUB(club_id),
    FOREIGN KEY (tier_code) REFERENCES MEMBERSHIP_TIER(tier_code),
    FOREIGN KEY (tier_code, home_club_id) REFERENCES PRICING(tier_code, club_id),
    FOREIGN KEY (autopay_method_id) REFERENCES PAYMENT_METHOD(method_id)
        DEFERRABLE INITIALLY DEFERRED,
    FOREIGN KEY (autopay_method_id, member_id) REFERENCES PAYMENT_METHOD(method_id, saved_by_member_id)
        DEFERRABLE INITIALLY DEFERRED
) STRICT;

CREATE TABLE EMERGENCY_CONTACT (
    member_id           INTEGER NOT NULL,
    contact_name        TEXT    NOT NULL,
    relationship        TEXT    NOT NULL,
    phone               TEXT    NOT NULL,
    PRIMARY KEY (member_id),
    FOREIGN KEY (member_id) REFERENCES MEMBER(member_id) ON DELETE CASCADE
) STRICT;

CREATE TABLE CHECK_IN (
    member_id           INTEGER NOT NULL,
    check_in_timestamp  TEXT    NOT NULL,
    club_id             INTEGER NOT NULL,
    PRIMARY KEY (member_id, check_in_timestamp),
    FOREIGN KEY (member_id) REFERENCES MEMBER(member_id) ON DELETE CASCADE,
    FOREIGN KEY (club_id) REFERENCES CLUB(club_id)
) STRICT;

CREATE TABLE TRAINING_SESSION (
    training_session_id INTEGER NOT NULL,
    session_date        TEXT    NOT NULL,
    time_slot           TEXT    NOT NULL,
    duration_minutes    INTEGER NOT NULL,
    status              TEXT    NOT NULL CHECK (status IN ('Scheduled', 'Completed', 'No-Show')),
    session_fee         REAL    NOT NULL,
    trainer_notes       TEXT,
    member_id           INTEGER NOT NULL,
    trainer_employee_id INTEGER NOT NULL,
    PRIMARY KEY (training_session_id),
    FOREIGN KEY (member_id) REFERENCES MEMBER(member_id),
    FOREIGN KEY (trainer_employee_id) REFERENCES TRAINER(employee_id)
) STRICT;

CREATE TABLE CLASS_CATALOG (
    catalog_code        TEXT    NOT NULL,
    title               TEXT    NOT NULL,
    description         TEXT    NOT NULL,
    intensity_rating    INTEGER NOT NULL,
    is_active           INTEGER NOT NULL DEFAULT 1 CHECK (is_active IN (0, 1)),
    PRIMARY KEY (catalog_code)
) STRICT;

CREATE TABLE CLASS_SESSION (
    class_session_id    INTEGER NOT NULL,
    session_date        TEXT    NOT NULL,
    start_time          TEXT    NOT NULL,
    end_time            TEXT    NOT NULL,
    catalog_code        TEXT    NOT NULL,
    club_id             INTEGER NOT NULL,
    area_code           TEXT    NOT NULL,
    trainer_employee_id INTEGER NOT NULL,
    PRIMARY KEY (class_session_id),
    FOREIGN KEY (catalog_code) REFERENCES CLASS_CATALOG(catalog_code),
    FOREIGN KEY (club_id, area_code) REFERENCES FACILITY_AREA(club_id, area_code),
    FOREIGN KEY (trainer_employee_id) REFERENCES TRAINER(employee_id)
) STRICT;

CREATE TABLE REGISTERS_FOR (
    member_id              INTEGER NOT NULL,
    class_session_id       INTEGER NOT NULL,
    registration_timestamp TEXT    NOT NULL,
    attendance_status      TEXT    NOT NULL DEFAULT 'Registered'
        CHECK (attendance_status IN ('Registered', 'Attended', 'Canceled', 'No-Show')),
    PRIMARY KEY (member_id, class_session_id),
    FOREIGN KEY (member_id) REFERENCES MEMBER(member_id),
    FOREIGN KEY (class_session_id) REFERENCES CLASS_SESSION(class_session_id)
) STRICT;

CREATE TABLE LOCKER (
    club_id              INTEGER NOT NULL,
    locker_number        TEXT    NOT NULL,
    combo_code           TEXT    NOT NULL,
    location_description TEXT    NOT NULL,
    PRIMARY KEY (club_id, locker_number),
    FOREIGN KEY (club_id) REFERENCES CLUB(club_id) ON DELETE CASCADE
) STRICT;

CREATE TABLE LOCKER_RENTAL (
    rental_id           INTEGER NOT NULL,
    start_date          TEXT    NOT NULL,
    end_date            TEXT,
    monthly_rate        REAL    NOT NULL,
    member_id           INTEGER NOT NULL,
    club_id             INTEGER NOT NULL,
    locker_number       TEXT    NOT NULL,
    PRIMARY KEY (rental_id),
    FOREIGN KEY (member_id) REFERENCES MEMBER(member_id),
    FOREIGN KEY (club_id, locker_number) REFERENCES LOCKER(club_id, locker_number)
) STRICT;

CREATE UNIQUE INDEX UX_LOCKER_RENTAL_ACTIVE_MEMBER
    ON LOCKER_RENTAL(member_id) WHERE end_date IS NULL;

CREATE UNIQUE INDEX UX_LOCKER_RENTAL_ACTIVE_LOCKER
    ON LOCKER_RENTAL(club_id, locker_number) WHERE end_date IS NULL;

CREATE TABLE PRO_SHOP (
    club_id             INTEGER NOT NULL,
    store_name          TEXT    NOT NULL,
    sq_footage          INTEGER NOT NULL,
    operating_hours     TEXT    NOT NULL,
    PRIMARY KEY (club_id),
    FOREIGN KEY (club_id) REFERENCES CLUB(club_id) ON DELETE CASCADE
) STRICT;

CREATE TABLE PRODUCT (
    item_code           TEXT    NOT NULL,
    item_name           TEXT    NOT NULL,
    category            TEXT    NOT NULL,
    retail_price        REAL    NOT NULL,
    PRIMARY KEY (item_code)
) STRICT;

CREATE TABLE STOCKS (
    club_id             INTEGER NOT NULL,
    item_code           TEXT    NOT NULL,
    quantity_on_hand    INTEGER NOT NULL,
    PRIMARY KEY (club_id, item_code),
    FOREIGN KEY (club_id) REFERENCES PRO_SHOP(club_id),
    FOREIGN KEY (item_code) REFERENCES PRODUCT(item_code)
) STRICT;

CREATE TABLE TAB_PURCHASE (
    tab_purchase_id     INTEGER NOT NULL,
    purchase_timestamp  TEXT    NOT NULL,
    member_id           INTEGER NOT NULL,
    club_id             INTEGER NOT NULL,
    PRIMARY KEY (tab_purchase_id),
    FOREIGN KEY (member_id) REFERENCES MEMBER(member_id),
    FOREIGN KEY (club_id) REFERENCES PRO_SHOP(club_id)
) STRICT;

CREATE TABLE INCLUDES (
    tab_purchase_id     INTEGER NOT NULL,
    item_code           TEXT    NOT NULL,
    quantity            INTEGER NOT NULL,
    unit_price          REAL    NOT NULL,
    PRIMARY KEY (tab_purchase_id, item_code),
    FOREIGN KEY (tab_purchase_id) REFERENCES TAB_PURCHASE(tab_purchase_id),
    FOREIGN KEY (item_code) REFERENCES PRODUCT(item_code)
) STRICT;

CREATE TABLE FEE_ASSESSMENT (
    invoice_id          INTEGER NOT NULL,
    billing_date        TEXT    NOT NULL,
    period_start        TEXT    NOT NULL,
    period_end          TEXT    NOT NULL,
    total_balance       REAL    NOT NULL,
    member_id           INTEGER NOT NULL,
    PRIMARY KEY (invoice_id),
    FOREIGN KEY (member_id) REFERENCES MEMBER(member_id)
) STRICT;

CREATE TABLE ASSESSMENT_LINE_ITEM (
    invoice_id          INTEGER NOT NULL,
    line_number         INTEGER NOT NULL,
    charge_type         TEXT    NOT NULL,
    description         TEXT    NOT NULL,
    amount              REAL    NOT NULL,
    rental_id           INTEGER,
    training_session_id INTEGER,
    tab_purchase_id     INTEGER,
    PRIMARY KEY (invoice_id, line_number),
    UNIQUE (training_session_id),
    UNIQUE (tab_purchase_id),
    CHECK (
        (charge_type = 'Membership Dues'
            AND rental_id IS NULL AND training_session_id IS NULL AND tab_purchase_id IS NULL)
     OR (charge_type = 'Locker Rental'
            AND rental_id IS NOT NULL AND training_session_id IS NULL AND tab_purchase_id IS NULL)
     OR (charge_type = 'Personal Training'
            AND training_session_id IS NOT NULL AND rental_id IS NULL AND tab_purchase_id IS NULL)
     OR (charge_type = 'Pro Shop Tab'
            AND tab_purchase_id IS NOT NULL AND rental_id IS NULL AND training_session_id IS NULL)
    ),
    FOREIGN KEY (invoice_id) REFERENCES FEE_ASSESSMENT(invoice_id) ON DELETE CASCADE,
    FOREIGN KEY (rental_id) REFERENCES LOCKER_RENTAL(rental_id),
    FOREIGN KEY (training_session_id) REFERENCES TRAINING_SESSION(training_session_id),
    FOREIGN KEY (tab_purchase_id) REFERENCES TAB_PURCHASE(tab_purchase_id)
) STRICT;

CREATE TABLE PAYMENT_METHOD (
    method_id           INTEGER NOT NULL,
    method_type         TEXT    NOT NULL CHECK (method_type IN ('Credit Card', 'ACH')),
    saved_by_member_id  INTEGER,
    PRIMARY KEY (method_id),
    UNIQUE (method_id, saved_by_member_id),
    FOREIGN KEY (saved_by_member_id) REFERENCES MEMBER(member_id)
) STRICT;

CREATE TABLE CREDIT_CARD (
    method_id           INTEGER NOT NULL,
    cardholder_name     TEXT    NOT NULL,
    card_token          TEXT    NOT NULL,
    exp_mo_yr           TEXT    NOT NULL,
    billing_postal_code TEXT    NOT NULL,
    PRIMARY KEY (method_id),
    FOREIGN KEY (method_id) REFERENCES PAYMENT_METHOD(method_id) ON DELETE CASCADE
) STRICT;

CREATE TABLE BANK (
    routing_number      TEXT    NOT NULL,
    bank_name           TEXT    NOT NULL,
    PRIMARY KEY (routing_number)
) STRICT;

CREATE TABLE ACH_ACCOUNT (
    method_id             INTEGER NOT NULL,
    account_holder        TEXT    NOT NULL,
    account_type          TEXT    NOT NULL CHECK (account_type IN ('Checking', 'Savings')),
    masked_account_number TEXT    NOT NULL,
    routing_number        TEXT    NOT NULL,
    PRIMARY KEY (method_id),
    FOREIGN KEY (method_id) REFERENCES PAYMENT_METHOD(method_id) ON DELETE CASCADE,
    FOREIGN KEY (routing_number) REFERENCES BANK(routing_number)
) STRICT;

CREATE TABLE PAYMENT_TRANSACTION (
    transaction_id           INTEGER NOT NULL,
    payment_timestamp        TEXT    NOT NULL,
    amount                   REAL    NOT NULL,
    status                   TEXT    NOT NULL CHECK (status IN ('Success', 'Failed', 'Pending')),
    member_id                INTEGER NOT NULL,
    method_id                INTEGER,
    processed_by_employee_id INTEGER,
    PRIMARY KEY (transaction_id),
    CHECK (method_id IS NOT NULL OR processed_by_employee_id IS NOT NULL),
    FOREIGN KEY (member_id) REFERENCES MEMBER(member_id),
    FOREIGN KEY (method_id) REFERENCES PAYMENT_METHOD(method_id),
    FOREIGN KEY (processed_by_employee_id) REFERENCES STAFF(employee_id)
) STRICT;

CREATE TABLE APPLIES_TO (
    transaction_id      INTEGER NOT NULL,
    invoice_id          INTEGER NOT NULL,
    amount_applied      REAL    NOT NULL,
    PRIMARY KEY (transaction_id, invoice_id),
    FOREIGN KEY (transaction_id) REFERENCES PAYMENT_TRANSACTION(transaction_id),
    FOREIGN KEY (invoice_id) REFERENCES FEE_ASSESSMENT(invoice_id)
) STRICT;

CREATE VIEW CLUB_VIEW AS
SELECT
    c.club_id,
    c.location_name AS club_name,
    c.street_address || ', ' || c.city || ', ' || c.state AS address,
    CASE WHEN p.club_id IS NULL THEN 'NO_PRO_SHOP' ELSE 'PRO-SHOP' END AS pro_shop,
    COUNT(CASE WHEN m.tier_code = 'BASIC' THEN 1 END) AS basic_members,
    COUNT(CASE WHEN m.tier_code = 'SIGNATURE' THEN 1 END) AS signature_members,
    COUNT(CASE WHEN m.tier_code = 'EXECUTIVE' THEN 1 END) AS executive_members,
    COUNT(m.member_id) AS total_members
FROM CLUB c
LEFT JOIN PRO_SHOP p ON p.club_id = c.club_id
LEFT JOIN MEMBER m ON m.home_club_id = c.club_id
GROUP BY c.club_id, c.location_name, c.street_address, c.city, c.state, p.club_id
ORDER BY c.club_id;

CREATE VIEW LOCKER_VIEW AS
SELECT
    l.club_id,
    c.location_name AS club_name,
    l.locker_number,
    l.location_description,
    CASE WHEN EXISTS (
        SELECT 1
        FROM LOCKER_RENTAL r
        WHERE r.club_id = l.club_id
          AND r.locker_number = l.locker_number
          AND r.end_date IS NULL
    ) THEN 'RENTED' ELSE 'AVAILABLE' END AS locker_status
FROM LOCKER l
JOIN CLUB c ON c.club_id = l.club_id
ORDER BY l.club_id, l.locker_number;

CREATE VIEW SCHEDULE_VIEW AS
SELECT
    cs.session_date,
    cs.club_id,
    c.location_name AS club_name,
    cs.class_session_id,
    cc.title AS class_name,
    cs.start_time,
    cs.end_time,
    COUNT(r.member_id) AS registered_members
FROM CLASS_SESSION cs
JOIN CLUB c ON c.club_id = cs.club_id
JOIN CLASS_CATALOG cc ON cc.catalog_code = cs.catalog_code
LEFT JOIN REGISTERS_FOR r
       ON r.class_session_id = cs.class_session_id
      AND r.attendance_status <> 'Canceled'
GROUP BY cs.session_date, cs.club_id, c.location_name, cs.class_session_id, cc.title, cs.start_time, cs.end_time
ORDER BY cs.session_date, cs.club_id, cs.start_time;
