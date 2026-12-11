import random, datetime as dt, calendar, re, sys
from collections import defaultdict

R = random.Random(3241)
D = dt.date
def ds(d): return d.isoformat()
def ts(d, h, m, s=0): return f"{d.isoformat()} {h:02d}:{m:02d}:{s:02d}"
def cents(x): return int(round(x * 100))
def money(c): return f"{c // 100}.{c % 100:02d}"

T = defaultdict(list)
COLS = {}
def add(table, cols, row):
    COLS[table] = cols
    T[table].append(row)

# ------------------------------------------------------------------ clubs
CLUBS = [
    (1, 'FFL Short North', '1180 N High St', 'Columbus', 'OH', '614', '2018-04-14', 25.00, '43201', (34.99, 54.99, 89.99), True, ['GYM', 'STU1', 'CYC', 'SAUNA']),
    (2, 'FFL Easton', '4040 Easton Station', 'Columbus', 'OH', '614', '2019-09-07', 25.00, '43219', (34.99, 54.99, 89.99), False, ['GYM', 'STU1', 'POOL']),
    (3, 'FFL Grandview', '1350 W 5th Ave', 'Columbus', 'OH', '614', '2021-02-20', 22.00, '43212', (34.99, 54.99, 89.99), False, ['GYM', 'STU1']),
    (4, 'FFL Dublin', '6750 Perimeter Dr', 'Dublin', 'OH', '614', '2020-06-13', 30.00, '43017', (39.99, 59.99, 94.99), True, ['GYM', 'STU1', 'POOL', 'SAUNA']),
    (5, 'FFL Westerville', '600 S State St', 'Westerville', 'OH', '614', '2022-03-05', 20.00, '43081', (32.99, 52.99, 87.99), False, ['GYM', 'STU1']),
    (6, 'FFL Cincinnati OTR', '1400 Vine St', 'Cincinnati', 'OH', '513', '2019-05-18', 28.00, '45202', (36.99, 56.99, 91.99), True, ['GYM', 'STU1', 'CYC']),
    (7, 'FFL Cleveland Ohio City', '2000 W 25th St', 'Cleveland', 'OH', '216', '2021-10-09', 24.00, '44113', (33.99, 53.99, 88.99), False, ['GYM', 'STU1', 'POOL']),
    (8, 'FFL Ann Arbor', '300 S State St', 'Ann Arbor', 'MI', '734', '2020-08-22', 32.00, '48104', (41.99, 61.99, 96.99), True, ['GYM', 'STU1', 'CYC', 'SAUNA']),
    (9, 'FFL Detroit Midtown', '4100 Woodward Ave', 'Detroit', 'MI', '313', '2022-11-12', 26.00, '48201', (35.99, 55.99, 90.99), False, ['GYM', 'STU1']),
    (10, 'FFL Indianapolis Mass Ave', '500 Massachusetts Ave', 'Indianapolis', 'IN', '317', '2023-07-29', 21.00, '46204', (31.99, 51.99, 86.99), False, ['GYM', 'STU1', 'POOL']),
]
CLUB = {c[0]: c for c in CLUBS}
AREA_INFO = {'GYM': ('Main Gym Floor', 150), 'STU1': ('Group Fitness Studio', 30), 'CYC': ('Cycling Studio', 20),
             'POOL': ('Lap Pool', 24), 'SAUNA': ('Sauna', 8)}

FIRST = ['Olivia', 'Liam', 'Emma', 'Noah', 'Ava', 'Elijah', 'Sophia', 'James', 'Isabella', 'Lucas', 'Mia', 'Mason',
         'Amelia', 'Ethan', 'Harper', 'Logan', 'Evelyn', 'Aiden', 'Abigail', 'Jackson', 'Ella', 'Caleb', 'Grace', 'Owen',
         'Chloe', 'Wyatt', 'Nora', 'Henry', 'Lily', 'Samuel', 'Zoe', 'David', 'Hannah', 'Daniel', 'Aaliyah', 'Matthew',
         'Priya', 'Arjun', 'Mei', 'Kenji', 'Sofia', 'Diego', 'Fatima', 'Omar', 'Nadia', 'Andre', 'Keisha', 'Marcus',
         'Rachel', 'Tyler', 'Megan', 'Brandon', 'Lauren', 'Jordan', 'Alexis', 'Kevin', 'Natalie', 'Ryan', 'Brianna', 'Eric',
         'Julia', 'Nathan', 'Maya', 'Gabriel', 'Leah', 'Isaac', 'Vanessa', 'Victor', 'Tessa', 'Colin']
LAST = ['Smith', 'Johnson', 'Williams', 'Brown', 'Jones', 'Garcia', 'Miller', 'Davis', 'Rodriguez', 'Martinez',
        'Hernandez', 'Lopez', 'Wilson', 'Anderson', 'Thomas', 'Taylor', 'Moore', 'Jackson', 'Martin', 'Lee', 'Thompson',
        'White', 'Harris', 'Clark', 'Lewis', 'Robinson', 'Walker', 'Young', 'Allen', 'King', 'Wright', 'Scott', 'Nguyen',
        'Hill', 'Green', 'Adams', 'Baker', 'Nelson', 'Carter', 'Mitchell', 'Patel', 'Roberts', 'Turner', 'Phillips',
        'Campbell', 'Parker', 'Evans', 'Edwards', 'Collins', 'Stewart', 'Kim', 'Chen', 'Shah', 'Murphy', 'Cook', 'Rogers',
        'Reed', 'Bailey', 'Cooper', 'Howard', 'Ward', 'Brooks', 'Kelly', 'Sanders', 'Price', 'Bennett', 'Wood', 'Barnes',
        'Ross', 'Henderson', 'Coleman', 'Jenkins', 'Perry', 'Powell', 'Long', 'Patterson', 'Hughes', 'Flores', 'Okafor']
used_names = set()
def person():
    while True:
        n = f"{R.choice(FIRST)} {R.choice(LAST)}"
        if n not in used_names:
            used_names.add(n)
            return n
used_phones = set()
def phone(area):
    while True:
        p = f"{area}-555-{R.randint(1000, 9999)}"
        if p not in used_phones:
            used_phones.add(p)
            return p
def rand_date(a, b):
    return a + dt.timedelta(days=R.randint(0, (b - a).days))

TODAY = D(2026, 12, 11)

# ------------------------------------------------------------------ staff
staff = {}
emp = 100
TRAINER_COUNT = {1: 2, 2: 2, 3: 1, 4: 2, 5: 1, 6: 2, 7: 1, 8: 2, 9: 2, 10: 1}
MAINT_CLUBS = {1, 2, 4, 6, 8}
by_club_role = defaultdict(lambda: defaultdict(list))
for cid, *_ in CLUBS:
    area = CLUB[cid][5]
    roles = [('General Manager', 'Salary')] + [('Front Desk Associate', 'Hourly')]
    if cid in MAINT_CLUBS:
        roles.append(('Maintenance Technician', 'Hourly'))
    roles += [('Personal Trainer', 'Hourly')] * TRAINER_COUNT[cid]
    for k, (role, ptype) in enumerate(roles):
        emp += 1
        if role == 'General Manager':
            pay = R.choice([68000, 72000, 75000, 78500, 82000]); hire = rand_date(D(2018, 1, 1), D(2023, 6, 30))
        elif role == 'Front Desk Associate':
            pay = R.choice([15.50, 16.00, 16.75, 17.25]); hire = rand_date(D(2022, 1, 1), D(2026, 5, 31))
        elif role == 'Maintenance Technician':
            pay = R.choice([19.00, 20.50, 21.25]); hire = rand_date(D(2019, 1, 1), D(2025, 12, 31))
        else:
            senior = k == len(roles) - TRAINER_COUNT[cid]
            pay = 32.00 if senior else 26.00
            hire = rand_date(D(2018, 6, 1), D(2022, 12, 31)) if senior else rand_date(D(2024, 1, 1), D(2026, 9, 30))
        staff[emp] = dict(id=emp, name=person(), hire=hire, pay=pay, ptype=ptype, role=role, club=cid)
        by_club_role[cid][role].append(emp)
# make sure some trainers are brand new (no sessions yet)
newest = [by_club_role[c]['Personal Trainer'][-1] for c in (8, 9)]
for e in newest:
    staff[e]['hire'] = D(2026, 10, 6) if e == newest[0] else D(2026, 11, 3)

for cid, name, street, city, st, area, opened, rate, *_ in CLUBS:
    gm = by_club_role[cid]['General Manager'][0]
    add('CLUB', 'club_id, location_name, street_address, city, state, phone_number, opening_date, locker_base_rate, gm_employee_id',
        (cid, name, street, city, st, phone(area), opened, rate, gm))
for e, s in staff.items():
    add('STAFF', 'employee_id, full_name, hire_date, pay_rate, pay_type, primary_role, home_club_id',
        (e, s['name'], ds(s['hire']), s['pay'], s['ptype'], s['role'], s['club']))

# ------------------------------------------------------------------ trainers + mentoring
SPECIALTY = ['Strength & Conditioning', 'Yoga & Mobility', 'Weight Loss Coaching', 'Sports Performance',
             'Pilates & Core', 'Senior Fitness', 'Boxing & Kickboxing', 'Endurance & Cycling']
trainers = [e for e in staff if staff[e]['role'] == 'Personal Trainer']
seniors = [by_club_role[c]['Personal Trainer'][0] for c in CLUB if TRAINER_COUNT[c] == 2]
mentor = {}
for c in CLUB:
    tl = by_club_role[c]['Personal Trainer']
    if len(tl) == 2:
        mentor[tl[1]] = tl[0]
mentor[by_club_role[3]['Personal Trainer'][0]] = by_club_role[1]['Personal Trainer'][0]
mentor[by_club_role[7]['Personal Trainer'][0]] = by_club_role[6]['Personal Trainer'][0]
del mentor[by_club_role[2]['Personal Trainer'][1]]
trainer_spec = {}
for e in sorted(trainers, key=lambda x: (x in mentor, x)):
    sp = SPECIALTY[(e * 7) % len(SPECIALTY)]
    trainer_spec[e] = sp
    yrs = max(1, TODAY.year - staff[e]['hire'].year)
    first = staff[e]['name'].split()[0]
    bio = (f"{first} is a certified trainer focused on {sp.lower()} with {yrs} year{'s' if yrs > 1 else ''} of coaching experience at FFL."
           if e not in mentor else f"{first} is a newer FFL trainer specializing in {sp.lower()}, building a client base through mentorship.")
    add('TRAINER', 'employee_id, specialty, bio, mentor_employee_id', (e, sp, bio, mentor.get(e)))

# ------------------------------------------------------------------ shifts
shift_plan = [  # (employee picks, club, date, start, end)
    (by_club_role[2]['Front Desk Associate'][0], 1, D(2026, 12, 5), 6, 14),
    (by_club_role[2]['Front Desk Associate'][0], 2, D(2026, 12, 7), 14, 22),
    (by_club_role[1]['Front Desk Associate'][0], 1, D(2026, 12, 6), 6, 14),
    (by_club_role[1]['Front Desk Associate'][0], 3, D(2026, 12, 13), 8, 16),
    (by_club_role[3]['Front Desk Associate'][0], 3, D(2026, 12, 8), 6, 14),
    (by_club_role[4]['Maintenance Technician'][0], 5, D(2026, 12, 9), 7, 15),
    (by_club_role[4]['Maintenance Technician'][0], 4, D(2026, 12, 10), 7, 15),
    (by_club_role[6]['Front Desk Associate'][0], 6, D(2026, 12, 4), 14, 22),
    (by_club_role[8]['Personal Trainer'][0], 9, D(2026, 12, 12), 9, 13),
    (by_club_role[8]['Front Desk Associate'][0], 8, D(2026, 12, 11), 6, 14),
    (by_club_role[9]['Front Desk Associate'][0], 9, D(2026, 12, 14), 14, 22),
    (by_club_role[1]['Personal Trainer'][0], 2, D(2026, 12, 15), 16, 20),
    (by_club_role[7]['Front Desk Associate'][0], 7, D(2026, 12, 3), 6, 14),
    (by_club_role[10]['Front Desk Associate'][0], 10, D(2026, 12, 16), 6, 14),
]
for e, c, d, a, b in shift_plan:
    add('SHIFT', 'employee_id, shift_start, shift_end, club_id', (e, ts(d, a, 0), ts(d, b, 0), c))

# ------------------------------------------------------------------ facility areas, tiers, pricing
for cid, *rest in CLUBS:
    for code in CLUB[cid][11]:
        nm, occ = AREA_INFO[code]
        add('FACILITY_AREA', 'club_id, area_code, area_name, occupancy_limit', (cid, code, nm, occ))
TIERS = [('BASIC', 'Basic Single Club', 0), ('SIGNATURE', 'Signature Multi-Club', 2), ('EXECUTIVE', 'Executive All-Access', 5)]
for t in TIERS:
    add('MEMBERSHIP_TIER', 'tier_code, display_name, guest_pass_allowance', t)
price = {}
for cid, *_ in CLUBS:
    for (code, _, _), fee in zip(TIERS, CLUB[cid][9]):
        price[(code, cid)] = fee
        add('PRICING', 'tier_code, club_id, monthly_base_fee', (code, cid, fee))

# ------------------------------------------------------------------ members
TIERPLAN = {1: 'BBSSEBS', 2: 'BSSEB', 3: 'BBSE', 4: 'SBESB', 5: 'BBSB', 6: 'BSEBS', 7: 'BSBS', 8: 'SBEBS', 9: 'BBSE', 10: 'BSBB'}
TMAP = {'B': 'BASIC', 'S': 'SIGNATURE', 'E': 'EXECUTIVE'}
ENROLL_OVERRIDE = {(1, 6): D(2026, 12, 3), (10, 3): D(2026, 12, 8), (4, 4): D(2026, 11, 12), (8, 4): D(2026, 10, 20)}
members = {}
mid = 0
for cid, *_ in CLUBS:
    for k, t in enumerate(TIERPLAN[cid]):
        mid += 1
        name = person()
        first, last = name.lower().split()
        enr = ENROLL_OVERRIDE.get((cid, k), rand_date(D(2023, 1, 9), D(2026, 9, 15)))
        members[mid] = dict(id=mid, name=name, email=f"{first}.{last}@example.com", phone=phone(CLUB[cid][5]),
                            dob=rand_date(D(1962, 1, 1), D(2005, 12, 31)), enroll=enr, club=cid, tier=TMAP[t])
club_members = defaultdict(list)
for m in members.values():
    club_members[m['club']].append(m['id'])

# ------------------------------------------------------------------ lockers + rentals
lockers = {}
for cid, *_ in CLUBS:
    for num, room in (('M-101', "Men's Locker Room A"), ('M-102', "Men's Locker Room A"),
                      ('W-201', "Women's Locker Room A"), ('W-202', "Women's Locker Room A")):
        code = f"{R.randint(1, 39):02d}-{R.randint(1, 39):02d}-{R.randint(1, 39):02d}" if cid <= 5 else f"{R.randint(100000, 999999)}"
        lockers[(cid, num)] = (cid, num, code, room)
rentals = []
def rent(m, cid, num, start, end=None, rate=None):
    rentals.append(dict(id=len(rentals) + 1, member=m, club=cid, locker=num, start=start, end=end,
                        rate=rate if rate is not None else CLUB[cid][7]))
cm = club_members
rent(cm[1][0], 1, 'M-101', D(2025, 3, 1), D(2026, 6, 30), rate=22.00)
rent(cm[1][0], 1, 'M-102', D(2026, 8, 1))
rent(cm[1][2], 1, 'W-201', D(2026, 10, 16))
rent(cm[2][1], 2, 'W-201', D(2026, 9, 1), D(2026, 10, 12))
rent(cm[2][1], 2, 'W-202', D(2026, 10, 13))
rent(cm[4][0], 4, 'M-101', D(2026, 7, 1))
rent(cm[4][2], 4, 'W-201', D(2026, 11, 10))
rent(cm[5][1], 5, 'M-101', D(2026, 6, 1), D(2026, 11, 15))
rent(cm[6][2], 6, 'W-202', D(2026, 9, 20))
rent(cm[7][0], 7, 'M-102', D(2026, 12, 2))
rent(cm[8][1], 8, 'M-101', D(2026, 10, 1))
rent(cm[8][3], 8, 'W-201', D(2026, 10, 25), D(2026, 11, 20))
rent(cm[9][0], 9, 'W-202', D(2026, 5, 15))
rent(cm[10][1], 10, 'M-101', D(2026, 11, 3))

for r in rentals:
    if members[r['member']]['enroll'] >= r['start']:
        members[r['member']]['enroll'] = r['start'] - dt.timedelta(days=45)

REL = ['Spouse', 'Parent', 'Sibling', 'Partner', 'Friend', 'Spouse', 'Parent']
for m in members.values():
    rel = R.choice(REL)
    last = m['name'].split()[1]
    cname = m['name']
    while cname == m['name']:
        cname = (f"{R.choice(FIRST)} {last}" if rel in ('Spouse', 'Parent', 'Sibling') else person())
    m['contact'] = (m['id'], cname, rel, phone(CLUB[m['club']][5]))

# ------------------------------------------------------------------ check-ins
METRO = {1: [2, 3, 4, 5], 2: [1, 3, 5], 3: [1, 2, 4], 4: [1, 3], 5: [2, 1], 6: [7], 7: [6], 8: [9], 9: [8], 10: [6]}
checkins = []
for m in members.values():
    n = R.randint(2, 4)
    start = max(m['enroll'], D(2026, 11, 1))
    stamps = set()
    for _ in range(n):
        d = rand_date(start, TODAY)
        h, mi, se = R.choice([5, 6, 7, 11, 12, 17, 18, 19]), R.randint(0, 59), R.randint(0, 59)
        if m['tier'] == 'BASIC':
            c = m['club']
        elif m['tier'] == 'SIGNATURE':
            c = m['club'] if R.random() < 0.7 else R.choice(METRO[m['club']])
        else:
            c = m['club'] if R.random() < 0.6 else R.choice([x for x in CLUB if x != m['club']])
        stamps.add((ts(d, h, mi, se), c))
    for s, c in sorted(stamps):
        checkins.append((m['id'], s, c))

# ------------------------------------------------------------------ class catalog + sessions + registrations
CATALOG = [
    ('VF60', 'Vinyasa Flow 60', 'A 60-minute flowing yoga practice that links breath and movement.', 2, 1, 'STU1', 60),
    ('TBC45', 'Total Body Conditioning', 'Full-body strength and cardio circuit using dumbbells and bodyweight.', 4, 1, 'STU1', 45),
    ('AQUA45', 'Aqua Fit', 'Low-impact water workout that builds strength and endurance.', 2, 1, 'POOL', 45),
    ('RIDE45', 'Rhythm Ride', 'Indoor cycling set to music with climbs, sprints and intervals.', 4, 1, 'CYC', 45),
    ('HIIT30', 'HIIT Express', 'Thirty minutes of high-intensity intervals for busy schedules.', 5, 1, 'STU1', 30),
    ('PIL50', 'Mat Pilates', 'Core-focused Pilates on the mat for posture and stability.', 3, 1, 'STU1', 50),
    ('BOX45', 'Cardio Kickboxing', 'Kickboxing combinations for cardio, power and coordination.', 4, 1, 'STU1', 45),
    ('STEP45', 'Step Aerobics', 'Classic choreographed step workout. Retired from the catalog in November 2026.', 3, 0, 'STU1', 45),
]
CAT = {c[0]: c for c in CATALOG}
for c in CATALOG:
    add('CLASS_CATALOG', 'catalog_code, title, description, intensity_rating, is_active', c[:5])
SLOTS = [(6, 0), (9, 0), (12, 15), (17, 30), (18, 30)]
PAST_DATES = [D(2026, 11, 18), D(2026, 11, 24), D(2026, 12, 2), D(2026, 12, 6), D(2026, 12, 9)]
FUT_DATES = [D(2026, 12, 13), D(2026, 12, 15), D(2026, 12, 17), D(2026, 12, 19)]
sessions = []
sid = 0
for cid, *_ in CLUBS:
    areas = CLUB[cid][11]
    options = [c for c in CATALOG if c[4] == 1 and c[5] in areas]
    R.shuffle(options)
    plan = [('past', options[0]), ('past', options[1 % len(options)]), ('future', options[2 % len(options)])]
    if cid in (1, 4, 8):
        plan.append(('future', options[3 % len(options)]))
    used = set()
    for when, cat in plan:
        while True:
            d = R.choice(PAST_DATES if when == 'past' else FUT_DATES)
            h, mi = R.choice(SLOTS)
            if (d, h) not in used:
                used.add((d, h)); break
        sid += 1
        end = dt.datetime(2000, 1, 1, h, mi) + dt.timedelta(minutes=cat[6])
        tr = R.choice(by_club_role[cid]['Personal Trainer'])
        sessions.append(dict(id=sid, date=d, start=f"{h:02d}:{mi:02d}", end=end.strftime('%H:%M'), cat=cat[0], club=cid, area=cat[5], trainer=tr))
sid += 1
sessions.append(dict(id=sid, date=D(2026, 11, 5), start='18:30', end='19:15', cat='STEP45', club=5, area='STU1', trainer=by_club_role[5]['Personal Trainer'][0]))
sid += 1
sessions.append(dict(id=sid, date=D(2026, 11, 12), start='06:00', end='06:30', cat='HIIT30', club=10, area='STU1', trainer=by_club_role[10]['Personal Trainer'][0]))
sessions.sort(key=lambda s: (s['date'], s['club'], s['start']))
for i, s in enumerate(sessions, 1):
    s['id'] = i
regs = []
for s in sessions:
    if s['cat'] == 'HIIT30' and s['club'] == 10 and s['date'] == D(2026, 11, 12):
        continue
    pool = [m for m in club_members[s['club']] if members[m]['enroll'] < s['date'] - dt.timedelta(days=2)]
    visitors = [m for c in METRO[s['club']] for m in club_members[c]
                if members[m]['tier'] != 'BASIC' and members[m]['enroll'] < s['date'] - dt.timedelta(days=2)]
    k = min(len(pool), R.randint(2, 4))
    chosen = R.sample(pool, k) + (R.sample(visitors, 1) if visitors and R.random() < 0.5 else [])
    for idx, m in enumerate(chosen):
        rd = max(s['date'] - dt.timedelta(days=R.randint(1, 6)), members[m]['enroll'])
        rt = ts(rd, R.randint(7, 21), R.randint(0, 59), R.randint(0, 59))
        if s['cat'] == 'STEP45':
            st = 'Attended' if idx == 0 else 'No-Show'
        elif s['date'] < TODAY:
            st = R.choices(['Attended', 'No-Show', 'Canceled'], [70, 15, 15])[0]
        else:
            st = R.choices(['Registered', 'Canceled'], [85, 15])[0]
        regs.append((m, s['id'], rt, st))

# ------------------------------------------------------------------ training sessions
ts_rows = []
tsid = 0
NOTES = ['Worked on squat depth and bracing; increase load next week.', 'Upper-body push/pull circuit; good form on rows.',
         'Mobility focus for hips and thoracic spine.', 'Intervals on the bike plus core finisher.',
         'Deadlift technique review; cleared to progress to 155 lb.', 'Assessment session: baseline strength and goals set.',
         'Kettlebell complex and conditioning; strong effort.', 'Balance and stability work; ankle feeling better.']
active_trainers = [t for t in trainers if staff[t]['hire'] < D(2026, 9, 1)]
booking_members = R.sample([m for m in members if members[m]['enroll'] < D(2026, 9, 30)], 10)
plan = []
for i, m in enumerate(booking_members):
    home_tr = [t for t in by_club_role[members[m]['club']]['Personal Trainer'] if t in active_trainers] or [R.choice(active_trainers)]
    tr = home_tr[0]
    fee = 85.00 if tr in seniors else 65.00
    n = 1 + (i % 3)
    for j in range(n):
        d = R.choice([D(2026, 10, R.randint(2, 30)), D(2026, 11, R.randint(2, 28)), D(2026, 12, R.randint(1, 10)), D(2026, 12, R.randint(12, 19))])
        plan.append((d, m, tr, fee))
plan.sort()
past_n = 0
for d, m, tr, fee in plan:
    tsid += 1
    if d > TODAY:
        st, note = 'Scheduled', None
    elif (past_n := past_n + 1) % 6 == 0:
        st, note = 'No-Show', 'Member did not arrive; session not charged.'
    else:
        st, note = 'Completed', R.choice(NOTES)
    slot = R.choice(['06:00', '07:30', '12:00', '17:00', '18:30'])
    ts_rows.append(dict(id=tsid, date=d, slot=slot, dur=R.choice([30, 45, 60]), status=st, fee=fee, notes=note, member=m, trainer=tr))

# ------------------------------------------------------------------ pro shops, products, stock, tab purchases
SHOPS = {1: ('Short North Fuel Bar', 650, 'Mon-Fri 6:00-21:00; Sat-Sun 8:00-18:00'),
         4: ('Dublin Pro Shop', 900, 'Mon-Fri 5:30-22:00; Sat-Sun 7:00-19:00'),
         6: ('OTR Fuel & Gear', 480, 'Mon-Fri 6:00-20:00; Sat 8:00-16:00'),
         8: ('Ann Arbor Pro Shop', 720, 'Daily 6:00-21:00')}
PRODUCTS = [('SMO-BERRY', 'Berry Blast Protein Smoothie', 'Smoothie', 7.49),
            ('SMO-PBB', 'Peanut Butter Banana Smoothie', 'Smoothie', 7.49),
            ('FOOD-WRAP', 'Grilled Chicken Wrap', 'Prepared Food', 9.99),
            ('FOOD-BOWL', 'Quinoa Power Bowl', 'Prepared Food', 11.49),
            ('BAR-CHOC', 'Chocolate Protein Bar', 'Supplement', 3.29),
            ('SUP-WHEY', 'Whey Protein 2 lb', 'Supplement', 39.99),
            ('SUP-ELEC', 'Electrolyte Drink Mix (20 ct)', 'Supplement', 18.99),
            ('APP-TEE', 'FFL Performance Tee', 'Apparel', 24.99),
            ('APP-CAP', 'FFL Running Cap', 'Apparel', 19.99),
            ('GEAR-BTL', 'FFL Insulated Water Bottle', 'Workout Gear', 22.00),
            ('GEAR-BAND', 'Resistance Band Set', 'Workout Gear', 16.99),
            ('GEAR-GLOVE', 'Lifting Gloves', 'Workout Gear', 21.50)]
PROD = {p[0]: p for p in PRODUCTS}
STOCK = {1: [p[0] for p in PRODUCTS],
         4: ['SMO-BERRY', 'SMO-PBB', 'FOOD-WRAP', 'FOOD-BOWL', 'BAR-CHOC', 'SUP-WHEY', 'APP-TEE', 'GEAR-BTL'],
         6: ['SMO-BERRY', 'FOOD-WRAP', 'BAR-CHOC', 'SUP-ELEC', 'APP-TEE', 'APP-CAP', 'GEAR-BAND'],
         8: ['SMO-PBB', 'FOOD-BOWL', 'BAR-CHOC', 'SUP-WHEY', 'APP-CAP', 'GEAR-BTL']}
stock_rows = []
for c, items in STOCK.items():
    for it in items:
        cat = PROD[it][2]
        q = R.randint(12, 40) if cat in ('Smoothie', 'Prepared Food') else R.randint(3, 25)
        stock_rows.append((c, it, q))
OLD_BAR_PRICE = 2.99
tabs = []
tab_lines = []
for c in sorted(SHOPS):
    buyers = [m for m in club_members[c] if members[m]['enroll'] < D(2026, 10, 1)] + \
             [m for x in METRO[c] for m in club_members[x] if members[m]['tier'] != 'BASIC' and members[m]['enroll'] < D(2026, 10, 1)]
    n = {1: 5, 4: 4, 6: 3, 8: 3}[c]
    for _ in range(n):
        m = R.choice(buyers)
        d = R.choice([D(2026, 10, R.randint(1, 31)), D(2026, 11, R.randint(1, 30)), D(2026, 12, R.randint(1, 10))])
        t = dict(id=0, ts=ts(d, R.randint(6, 20), R.randint(0, 59), R.randint(0, 59)), date=d, member=m, club=c)
        items = R.sample(STOCK[c], R.randint(1, 3))
        t['lines'] = []
        for it in items:
            qty = R.choice([1, 1, 1, 2])
            up = OLD_BAR_PRICE if (it == 'BAR-CHOC' and d < D(2026, 11, 1)) else PROD[it][3]
            t['lines'].append((it, qty, up))
        tabs.append(t)
tabs.sort(key=lambda t: t['ts'])
for i, t in enumerate(tabs, 1):
    t['id'] = i

# ------------------------------------------------------------------ billing
CYCLES = [(D(2026, 11, 1), D(2026, 10, 1), D(2026, 10, 31)), (D(2026, 12, 1), D(2026, 11, 1), D(2026, 11, 30))]
invoices = []
lines = []
inv_id = 0
for bdate, ps, pe in CYCLES:
    mlabel = ps.strftime('%b %Y')
    dim = calendar.monthrange(ps.year, ps.month)[1]
    for m in sorted(members):
        mm = members[m]
        if mm['enroll'] > pe:
            continue
        inv_id += 1
        ln = []
        tier_name = {t[0]: t[1] for t in TIERS}[mm['tier']]
        ln.append(('Membership Dues', f"{tier_name} dues, {CLUB[mm['club']][1]}, {mlabel}", cents(price[(mm['tier'], mm['club'])]), None, None, None))
        for r in rentals:
            if r['member'] != m:
                continue
            a = max(r['start'], ps); b = min(r['end'] or pe, pe)
            days = (b - a).days + 1
            if days <= 0:
                continue
            amt = cents(r['rate'] * days / dim) if days < dim else cents(r['rate'])
            desc = f"Locker {r['locker']}, {CLUB[r['club']][1]}, {a.strftime('%b %d')}-{b.strftime('%b %d')}" + (" (prorated)" if days < dim else "")
            ln.append(('Locker Rental', desc, amt, r['id'], None, None))
        for s in ts_rows:
            if s['member'] == m and s['status'] == 'Completed' and ps <= s['date'] <= pe:
                desc = f"Personal training with {staff[s['trainer']]['name']}, {s['date'].isoformat()} {s['slot']} ({s['dur']} min)"
                ln.append(('Personal Training', desc, cents(s['fee']), None, s['id'], None))
        for t in tabs:
            if t['member'] == m and ps <= t['date'] <= pe:
                tot = sum(cents(up) * q for _, q, up in t['lines'])
                items = '; '.join(f"{q} x {PROD[it][1]}" for it, q, up in t['lines'])
                desc = f"{SHOPS[t['club']][0]} tab {t['ts'][:16]}: {items}"
                ln.append(('Pro Shop Tab', desc, tot, None, None, t['id']))
        total = sum(x[2] for x in ln)
        invoices.append(dict(id=inv_id, bdate=bdate, ps=ps, pe=pe, total=total, member=m))
        for k, x in enumerate(ln, 1):
            lines.append((inv_id, k) + x)

# ------------------------------------------------------------------ payment methods
BANKS = [('044000024', 'Huntington National Bank'), ('044000037', 'JPMorgan Chase Bank'), ('042000314', 'Fifth Third Bank'),
         ('043000096', 'PNC Bank'), ('041001039', 'KeyBank'), ('072000326', 'JPMorgan Chase Bank')]
methods = []
cards = []
achs = []
def new_card(m, saved=True):
    mid_ = len(methods) + 1
    holder = members[m]['name']
    methods.append((mid_, 'Credit Card', m if saved else None))
    cards.append((mid_, holder, 'tok_' + ''.join(R.choice('0123456789abcdef') for _ in range(16)),
                  f"{R.randint(1, 12):02d}/{R.randint(2027, 2030)}", CLUB[members[m]['club']][8]))
    return mid_
def new_ach(m, saved=True):
    mid_ = len(methods) + 1
    st = CLUB[members[m]['club']][4]
    banks = [b for b in BANKS if (b[0] == '072000326') == (st == 'MI')] if st == 'MI' else [b for b in BANKS if b[0] != '072000326']
    rt = R.choice(banks)[0]
    methods.append((mid_, 'ACH', m if saved else None))
    achs.append((mid_, members[m]['name'], R.choice(['Checking', 'Checking', 'Savings']), f"****{R.randint(1000, 9999)}", rt))
    return mid_
eligible = [m for m in sorted(members) if members[m]['enroll'] <= D(2026, 11, 30)]
R.shuffle(eligible)
profiles = {}
plist = (['autopay_card'] * 13 + ['autopay_ach'] * 5 + ['card_manual'] * 6 + ['ach_manual'] * 2 +
         ['both_autopay_ach'] * 2 + ['cash'] * 9 + ['transient'] * 4)
for m, p in zip(eligible, plist):
    profiles[m] = p
for m in members:
    profiles.setdefault(m, 'none')
autopay = {}
saved_card, saved_ach = {}, {}
for m in sorted(members):
    p = profiles[m]
    if p in ('autopay_card', 'card_manual', 'both_autopay_ach'):
        saved_card[m] = new_card(m)
    if p in ('autopay_ach', 'ach_manual', 'both_autopay_ach'):
        saved_ach[m] = new_ach(m)
    if p == 'autopay_card':
        autopay[m] = saved_card[m]
    if p in ('autopay_ach', 'both_autopay_ach'):
        autopay[m] = saved_ach[m]
newest_member = max(members, key=lambda x: members[x]['enroll'])
saved_card[newest_member] = new_card(newest_member)

# ------------------------------------------------------------------ payments
pays = []
applies = []
def pay(m, when, amount, status, method=None, staff_id=None, alloc=()):
    tid = len(pays) + 1
    pays.append((tid, when, amount, status, m, method, staff_id))
    for inv, amt in alloc:
        applies.append((tid, inv, amt))
    return tid
inv_by = defaultdict(dict)
for iv in invoices:
    inv_by[iv['member']][iv['bdate']] = iv
C1, C2 = D(2026, 11, 1), D(2026, 12, 1)
desk = lambda m: by_club_role[members[m]['club']]['Front Desk Associate'][0]
special_cash = [m for m in eligible if profiles[m] == 'cash' and members[m]['enroll'] <= D(2026, 10, 31)]
special_auto = [m for m in eligible if profiles[m] == 'autopay_card']
special_ach = [m for m in eligible if profiles[m] == 'autopay_ach']
delinquent = special_cash[0]
installment = special_cash[1]
late_combined = special_cash[2]
failed_retry = special_auto[0]
pending_ach = special_ach[0]
partial_c2 = [m for m in eligible if profiles[m] == 'card_manual'][0]
events = []
for m in sorted(members):
    p = profiles[m]
    for bdate in (C1, C2):
        iv = inv_by[m].get(bdate)
        if not iv:
            continue
        tot = iv['total']
        if m == delinquent:
            continue
        if m == late_combined:
            if bdate == C1:
                both = tot + inv_by[m][C2]['total']
                events.append((ts(D(2026, 12, 5), 17, 42, 10), m, both, 'Success', None, desk(m),
                               [(iv['id'], tot), (inv_by[m][C2]['id'], inv_by[m][C2]['total'])]))
            continue
        if m == installment and bdate == C1:
            half = tot // 2
            events.append((ts(D(2026, 11, 9), 18, 5, 33), m, half, 'Success', None, desk(m), [(iv['id'], half)]))
            events.append((ts(D(2026, 11, 23), 7, 48, 2), m, tot - half, 'Success', None, desk(m), [(iv['id'], tot - half)]))
            continue
        if p in ('autopay_card', 'autopay_ach', 'both_autopay_ach'):
            d = bdate + dt.timedelta(days=1)
            if m == failed_retry and bdate == C1:
                events.append((ts(d, 4, 0, 12), m, tot, 'Failed', autopay[m], None, []))
                events.append((ts(d + dt.timedelta(days=2), 4, 0, 9), m, tot, 'Success', autopay[m], None, [(iv['id'], tot)]))
                continue
            if m == pending_ach and bdate == C2:
                events.append((ts(D(2026, 12, 9), 4, 0, 15), m, tot, 'Pending', autopay[m], None, [(iv['id'], tot)]))
                continue
            events.append((ts(d, 4, 0, R.randint(0, 59)), m, tot, 'Success', autopay[m], None, [(iv['id'], tot)]))
        elif p in ('card_manual', 'ach_manual'):
            meth = saved_card.get(m) or saved_ach.get(m)
            if bdate == C2 and m == partial_c2:
                part = cents(50.00)
                events.append((ts(D(2026, 12, 6), 20, 14, 51), m, part, 'Success', meth, None, [(iv['id'], part)]))
                continue
            if bdate == C2 and R.random() < 0.5:
                continue
            d = bdate + dt.timedelta(days=R.randint(3, 9))
            events.append((ts(d, R.randint(8, 22), R.randint(0, 59), R.randint(0, 59)), m, tot, 'Success', meth, None, [(iv['id'], tot)]))
        elif p == 'cash':
            if bdate == C2 and R.random() < 0.6:
                continue
            d = bdate + dt.timedelta(days=R.randint(2, 8))
            events.append((ts(d, R.randint(7, 20), R.randint(0, 59), R.randint(0, 59)), m, tot, 'Success', None, desk(m), [(iv['id'], tot)]))
        elif p == 'transient':
            if bdate == C2 and R.random() < 0.5:
                continue
            d = bdate + dt.timedelta(days=R.randint(2, 8))
            meth = new_card(m, saved=False) if (m % 2 or bdate == C1) else new_ach(m, saved=False)
            in_person = R.random() < 0.4
            events.append((ts(d, R.randint(8, 20), R.randint(0, 59), R.randint(0, 59)), m, tot, 'Success', meth,
                           desk(m) if in_person else None, [(iv['id'], tot)]))
events.sort(key=lambda e: e[0])
for when, m, amt, st, meth, sf, alloc in events:
    pay(m, when, amt, st, meth, sf, alloc)

# ------------------------------------------------------------------ emit rows
for m in members.values():
    add('MEMBER', 'member_id, full_name, email, phone, dob, enrollment_date, home_club_id, tier_code, autopay_method_id',
        (m['id'], m['name'], m['email'], m['phone'], ds(m['dob']), ds(m['enroll']), m['club'], m['tier'], autopay.get(m['id'])))
for m in members.values():
    add('EMERGENCY_CONTACT', 'member_id, contact_name, relationship, phone', m['contact'])
for r in checkins:
    add('CHECK_IN', 'member_id, check_in_timestamp, club_id', r)
for s in sessions:
    add('CLASS_SESSION', 'class_session_id, session_date, start_time, end_time, catalog_code, club_id, area_code, trainer_employee_id',
        (s['id'], ds(s['date']), s['start'], s['end'], s['cat'], s['club'], s['area'], s['trainer']))
for r in sorted(regs, key=lambda r: (r[1], r[0])):
    add('REGISTERS_FOR', 'member_id, class_session_id, registration_timestamp, attendance_status', r)
for s in ts_rows:
    add('TRAINING_SESSION', 'training_session_id, session_date, time_slot, duration_minutes, status, session_fee, trainer_notes, member_id, trainer_employee_id',
        (s['id'], ds(s['date']), s['slot'], s['dur'], s['status'], s['fee'], s['notes'], s['member'], s['trainer']))
for k in sorted(lockers):
    add('LOCKER', 'club_id, locker_number, combo_code, location_description', lockers[k])
for r in rentals:
    add('LOCKER_RENTAL', 'rental_id, start_date, end_date, monthly_rate, member_id, club_id, locker_number',
        (r['id'], ds(r['start']), ds(r['end']) if r['end'] else None, r['rate'], r['member'], r['club'], r['locker']))
for c in sorted(SHOPS):
    add('PRO_SHOP', 'club_id, store_name, sq_footage, operating_hours', (c,) + SHOPS[c])
for p in PRODUCTS:
    add('PRODUCT', 'item_code, item_name, category, retail_price', p)
for r in stock_rows:
    add('STOCKS', 'club_id, item_code, quantity_on_hand', r)
for t in tabs:
    add('TAB_PURCHASE', 'tab_purchase_id, purchase_timestamp, member_id, club_id', (t['id'], t['ts'], t['member'], t['club']))
for t in tabs:
    for it, q, up in t['lines']:
        add('INCLUDES', 'tab_purchase_id, item_code, quantity, unit_price', (t['id'], it, q, up))
for b in BANKS:
    add('BANK', 'routing_number, bank_name', b)
for r in methods:
    add('PAYMENT_METHOD', 'method_id, method_type, saved_by_member_id', r)
for r in cards:
    add('CREDIT_CARD', 'method_id, cardholder_name, card_token, exp_mo_yr, billing_postal_code', r)
for r in achs:
    add('ACH_ACCOUNT', 'method_id, account_holder, account_type, masked_account_number, routing_number', r)
for iv in invoices:
    add('FEE_ASSESSMENT', 'invoice_id, billing_date, period_start, period_end, total_balance, member_id',
        (iv['id'], ds(iv['bdate']), ds(iv['ps']), ds(iv['pe']), ('M', iv['total']), iv['member']))
for l in lines:
    inv, ln, ctype, desc, amt, rid, tsid_, tid = l
    add('ASSESSMENT_LINE_ITEM', 'invoice_id, line_number, charge_type, description, amount, rental_id, training_session_id, tab_purchase_id',
        (inv, ln, ctype, desc, ('M', amt), rid, tsid_, tid))
for p in pays:
    tid, when, amt, st, m, meth, sf = p
    add('PAYMENT_TRANSACTION', 'transaction_id, payment_timestamp, amount, status, member_id, method_id, processed_by_employee_id',
        (tid, when, ('M', amt), st, m, meth, sf))
for a in applies:
    add('APPLIES_TO', 'transaction_id, invoice_id, amount_applied', (a[0], a[1], ('M', a[2])))

ORDER = ['CLUB', 'STAFF', 'SHIFT', 'TRAINER', 'FACILITY_AREA', 'MEMBERSHIP_TIER', 'PRICING', 'MEMBER', 'EMERGENCY_CONTACT',
         'CHECK_IN', 'CLASS_CATALOG', 'CLASS_SESSION', 'REGISTERS_FOR', 'TRAINING_SESSION', 'LOCKER', 'LOCKER_RENTAL',
         'PRO_SHOP', 'PRODUCT', 'STOCKS', 'TAB_PURCHASE', 'INCLUDES', 'BANK', 'PAYMENT_METHOD', 'CREDIT_CARD',
         'ACH_ACCOUNT', 'FEE_ASSESSMENT', 'ASSESSMENT_LINE_ITEM', 'PAYMENT_TRANSACTION', 'APPLIES_TO']
def lit(v):
    if v is None: return 'NULL'
    if isinstance(v, tuple) and v[0] == 'M': return money(v[1])
    if isinstance(v, bool): return '1' if v else '0'
    if isinstance(v, int): return str(v)
    if isinstance(v, float): return f"{v:.2f}"
    return "'" + str(v).replace("'", "''") + "'"

schema = open(sys.argv[1]).read()
schema = schema.replace('PRAGMA foreign_keys = ON;\n', '')
schema = re.sub(r'CREATE TABLE (\w+)', r'CREATE TABLE IF NOT EXISTS \1', schema)
schema = re.sub(r'CREATE UNIQUE INDEX (\w+)', r'CREATE UNIQUE INDEX IF NOT EXISTS \1', schema)
schema = re.sub(r'CREATE VIEW (\w+)', r'CREATE VIEW IF NOT EXISTS \1', schema)
out = ['PRAGMA foreign_keys = ON;', '', schema.strip(), '', 'BEGIN TRANSACTION;', '']
assert set(ORDER) == set(T), set(ORDER) ^ set(T)
for t in ORDER:
    rows = T[t]
    out.append(f"INSERT INTO {t} ({COLS[t]}) VALUES")
    out.append(',\n'.join('    (' + ', '.join(lit(v) for v in r) + ')' for r in rows) + ';')
    out.append('')
out.append('COMMIT;')
open(sys.argv[2], 'w').write('\n'.join(out) + '\n')
print({t: len(T[t]) for t in ORDER})
