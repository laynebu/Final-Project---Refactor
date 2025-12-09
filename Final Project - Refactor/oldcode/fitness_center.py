'''
Campus Fitness Center Management - Procedural Version

This is intentionally written in a procedural, non-OOP style so that it can be
refactored into an object-oriented design.

Features:
- Manage members (add, list, update status)
- Manage classes (create, list, enroll members)
- Manage trainer schedules
- Simple billing with membership-type-based discounts

Data is stored in in-memory dictionaries and lists.
'''

import sys

# 'Global' data structures ---------------------------------------------

members = []  # list of dicts: {id, name, membership_type, active, balance}
fitness_classes = []  # list of dicts: {id, name, difficulty, capacity, enrolled_ids}
trainers = []  # list of dicts: {id, name, specialty, schedule}
next_member_id = 1
next_class_id = 1
next_trainer_id = 1

# Utility functions -----------------------------------------------------

def read_int(prompt, min_value=None, max_value=None):
    while True:
        try:
            value = int(input(prompt))
            if min_value is not None and value < min_value:
                print(f'Please enter a value >= {min_value}')
                continue
            if max_value is not None and value > max_value:
                print(f'Please enter a value <= {max_value}')
                continue
            return value
        except ValueError:
            print('Please enter a valid integer.')


def read_nonempty(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print('Input cannot be empty.')


def pause():
    input('\nPress Enter to continue...')

# Member-related functions ----------------------------------------------

def add_member():
    global next_member_id

    print('\n=== Add New Member ===')
    name = read_nonempty('Name: ')
    print('Membership types: student, faculty, community')
    membership_type = input('Membership type: ').strip().lower()
    if membership_type not in ('student', 'faculty', 'community'):
        print("Unknown membership type. Defaulting to 'community'.")
        membership_type = 'community'

    member = {
        'id': next_member_id,
        'name': name,
        'membership_type': membership_type,
        'active': True,
        'balance': 0.0,
    }
    members.append(member)
    print(f'Member added with id {next_member_id}')
    next_member_id += 1

def list_members(show_details=True):
    print('\n=== Members ===')
    if not members:
        print('No members found.')
    for m in members:
        if show_details:
            status = 'Active' if m['active'] else 'Inactive'
            print(
                f'[{m['id']}] {m['name']} ({m['membership_type']}, {status}) '
                f'Balance: ${m['balance']:.2f}'
            )
        else:
            print(f'[{m['id']}] {m['name']}')
    print()

def find_member_by_id(member_id):
    for m in members:
        if m['id'] == member_id:
            return m
    return None

def deactivate_member():
    print('\n=== Deactivate Member ===')
    list_members(show_details=False)
    mid = read_int('Enter member id to deactivate: ')
    member = find_member_by_id(mid)
    if member is None:
        print('Member not found.')
        return
    if not member['active']:
        print('Member is already inactive.')
        return
    member['active'] = False
    print(f'Member {member['name']} is now inactive.')

def add_charge_to_member():
    print('\n=== Add Charge to Member ===')
    list_members(show_details=False)
    mid = read_int('Enter member id to charge: ')
    member = find_member_by_id(mid)
    if member is None:
        print('Member not found.')
        return
    try:
        amount = float(input('Charge amount: $'))
    except ValueError:
        print('Invalid amount.')
        return
    member['balance'] += amount
    print(f"Added ${amount:.2f} to {member['name/']}/'s balance.")

def apply_payment_from_member():
    print('\n=== Record Payment ===')
    list_members(show_details=False)
    mid = read_int('Enter member id: ')
    member = find_member_by_id(mid)
    if member is None:
        print('Member not found.')
        return
    try:
        amount = float(input('Payment amount: $'))
    except ValueError:
        print('Invalid amount.')
        return
    member['balance'] -= amount
    print(f'Recorded payment of ${amount:.2f} from {member['name']}.')

# Class-related functions -----------------------------------------------

def create_class():
    global next_class_id
    print('\n=== Create Fitness Class ===')
    name = read_nonempty('Class name: ')
    difficulty = input('Difficulty (beginner/intermediate/advanced): ').strip().lower()
    if difficulty not in ('beginner', 'intermediate', 'advanced'):
        print("Unknown difficulty. Defaulting to 'beginner'.")
        difficulty = 'beginner'
    capacity = read_int('Capacity: ', min_value=1)

    fitness_class = {
        'id': next_class_id,
        'name': name,
        'difficulty': difficulty,
        'capacity': capacity,
        'enrolled_ids': [],
    }
    fitness_classes.append(fitness_class)
    print(f'Fitness class created with id {next_class_id}')
    next_class_id += 1

def list_classes(show_enrollment=True):
    print('\n=== Fitness Classes ===')
    if not fitness_classes:
        print('No classes found.')
    for c in fitness_classes:
        if show_enrollment:
            print(
                f'[{c['id']}] {c['name']} '
                f'({c['difficulty']}, capacity {c['capacity']}, '
                f'enrolled {len(c['enrolled_ids'])})'
            )
        else:
            print(f'[{c['id']}] {c['name']}')
    print()

def find_class_by_id(class_id):
    for c in fitness_classes:
        if c['id'] == class_id:
            return c
    return None

def enroll_member_in_class():
    print('\n=== Enroll Member in Class ===')
    list_members(show_details=False)
    mid = read_int('Enter member id: ')
    member = find_member_by_id(mid)
    if member is None:
        print('Member not found.')
        return
    if not member['active']:
        print('Cannot enroll an inactive member.')
        return

    list_classes(show_enrollment=False)
    cid = read_int('Enter class id: ')
    fclass = find_class_by_id(cid)
    if fclass is None:
        print('Class not found.')
        return

    if len(fclass['enrolled_ids']) >= fclass['capacity']:
        print('Class is full.')
        return

    if mid in fclass['enrolled_ids']:
        print('Member is already enrolled in this class.')
        return

    fclass['enrolled_ids'].append(mid)
    print(f'Enrolled {member['name']} in {fclass['name']}.')

    # Add charge with manual discount rules (good refactor target)
    base_fee = 10.0
    if member['membership_type'] == 'student':
        discounted_fee = base_fee * 0.5
    elif member['membership_type'] == 'faculty':
        discounted_fee = base_fee * 0.75
    else:
        discounted_fee = base_fee
    member['balance'] += discounted_fee
    print(
        f'Charged ${discounted_fee:.2f} for class (base ${base_fee:.2f}, '
        f'type: {member['membership_type']}).'
    )

def list_class_roster():
    print('\n=== Class Roster ===')
    list_classes(show_enrollment=False)
    cid = read_int('Enter class id: ')
    fclass = find_class_by_id(cid)
    if fclass is None:
        print('Class not found.')
        return

    print(f'\nRoster for {fclass['name']}:')
    if not fclass['enrolled_ids']:
        print('No members enrolled.')
        return

    for mid in fclass['enrolled_ids']:
        m = find_member_by_id(mid)
        if m:
            print(f'- {m['name']} ({m['membership_type']})')

# Trainer-related functions ---------------------------------------------

def add_trainer():
    global next_trainer_id
    print('\n=== Add Trainer ===')
    name = read_nonempty('Trainer name: ')
    specialty = read_nonempty('Specialty (e.g., yoga, strength, cardio): ')
    schedule = []
    print('Enter trainer availability (e.g., Mon 9-11). Leave blank to stop.')
    while True:
        slot = input('Availability: ').strip()
        if not slot:
            break
        schedule.append(slot)

    trainer = {
        'id': next_trainer_id,
        'name': name,
        'specialty': specialty,
        'schedule': schedule,
    }
    trainers.append(trainer)
    print(f'Trainer added with id {next_trainer_id}')
    next_trainer_id += 1

def list_trainers(show_schedule=True):
    print('\n=== Trainers ===')
    if not trainers:
        print('No trainers found.')
    for t in trainers:
        if show_schedule:
            schedule_str = ', '.join(t['schedule']) if t['schedule'] else 'No availability'
            print(
                f'[{t['id']}] {t['name']} - {t['specialty']} '
                f'(Schedule: {schedule_str})'
            )
        else:
            print(f'[{t['id']}] {t['name']}')
    print()

def find_trainer_by_id(trainer_id):
    for t in trainers:
        if t['id'] == trainer_id:
            return t
    return None

def update_trainer_schedule():
    print('\n=== Update Trainer Schedule ===')
    list_trainers(show_schedule=False)
    tid = read_int('Enter trainer id: ')
    trainer = find_trainer_by_id(tid)
    if trainer is None:
        print('Trainer not found.')
        return

    print('Current schedule:')
    for s in trainer['schedule']:
        print(f'- {s}')

    print('1. Replace schedule')
    print('2. Add to schedule')
    choice = read_int('Choice: ', min_value=1, max_value=2)

    if choice == 1:
        trainer['schedule'] = []
        print('Enter new availability (blank to finish):')
        while True:
            slot = input('Availability: ').strip()
            if not slot:
                break
            trainer['schedule'].append(slot)
    else:
        print('Enter additional availability (blank to finish):')
        while True:
            slot = input('Availability: ').strip()
            if not slot:
                break
            trainer['schedule'].append(slot)

    print('Updated schedule:')
    for s in trainer['schedule']:
        print(f'- {s}')

# Reporting / summaries -------------------------------------------------

def show_summary_report():
    print('\n=== Summary Report ===')
    total_members = len(members)
    active_members = sum(1 for m in members if m['active'])
    total_balance = sum(m['balance'] for m in members)

    print(f'Total members: {total_members}')
    print(f'Active members: {active_members}')
    print(f'Total outstanding balance: ${total_balance:.2f}')

    print('\nClasses:')
    for c in fitness_classes:
        print(
            f'- {c['name']} ({c['difficulty']}): '
            f'{len(c['enrolled_ids'])}/{c['capacity']} enrolled'
        )

    print('\nTrainers:')
    for t in trainers:
        print(f'- {t['name']} ({t['specialty']})')

    print()

# Menus -----------------------------------------------------------------

def member_menu():
    while True:
        print('\n=== Member Menu ===')
        print('1. Add member')
        print('2. List members')
        print('3. Deactivate member')
        print('4. Add charge to member')
        print('5. Record payment from member')
        print('6. Back to main menu')
        choice = read_int('Choice: ', min_value=1, max_value=6)

        if choice == 1:
            add_member()
        elif choice == 2:
            list_members()
        elif choice == 3:
            deactivate_member()
        elif choice == 4:
            add_charge_to_member()
        elif choice == 5:
            apply_payment_from_member()
        elif choice == 6:
            break

        pause()

def classes_menu():
    while True:
        print('\n=== Classes Menu ===')
        print('1. Create fitness class')
        print('2. List fitness classes')
        print('3. Enroll member in class')
        print('4. Show class roster')
        print('5. Back to main menu')
        choice = read_int('Choice: ', min_value=1, max_value=5)

        if choice == 1:
            create_class()
        elif choice == 2:
            list_classes()
        elif choice == 3:
            enroll_member_in_class()
        elif choice == 4:
            list_class_roster()
        elif choice == 5:
            break

        pause()

def trainer_menu():
    while True:
        print('\n=== Trainer Menu ===')
        print('1. Add trainer')
        print('2. List trainers')
        print('3. Update trainer schedule')
        print('4. Back to main menu')
        choice = read_int('Choice: ', min_value=1, max_value=4)

        if choice == 1:
            add_trainer()
        elif choice == 2:
            list_trainers()
        elif choice == 3:
            update_trainer_schedule()
        elif choice == 4:
            break

        pause()

def main_menu():
    while True:
        print('\n=== Campus Fitness Center Management ===')
        print('1. Manage members')
        print('2. Manage classes')
        print('3. Manage trainers')
        print('4. Show summary report')
        print('5. Exit')
        choice = read_int('Choice: ', min_value=1, max_value=5)

        if choice == 1:
            member_menu()
        elif choice == 2:
            classes_menu()
        elif choice == 3:
            trainer_menu()
        elif choice == 4:
            show_summary_report()
            pause()
        elif choice == 5:
            print('Goodbye!')
            sys.exit(0)

if __name__ == '__main__':
    main_menu()