
# Tuition Centre Management System
# Filename: tuition_centre.py
# Text files used:
# users.txt, students.txt, subjects.txt, classes.txt, payments.txt, requests.txt

import os

# Constants
MAX_LOGIN_ATTEMPTS = 3
USER_FILE = "users.txt"
STUDENT_FILE = "students.txt"
SUBJECT_FILE = "subjects.txt"
CLASS_FILE = "classes.txt"
PAYMENT_FILE = "payments.txt"
REQUEST_FILE = "requests.txt"
NOTE_FILE = "student_notes.txt"

# ------------------------ Utility Functions ------------------------
def load_users():
    if not os.path.exists(USER_FILE):
        return []
    users = []
    with open(USER_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) == 3:
                users.append(parts)  # Appends [username, password, role]
    return users



def save_user(username, password, role):
    with open(USER_FILE, 'a') as f:
        f.write(f"{username},{password},{role}\n")


def get_suggested_charge(subject):
    subject = subject.lower()
    if subject in ['account', 'business', 'art']:
        return 180
    elif subject in ['biology', 'chemistry', 'physics']:
        return 200
    return 150

def input_number(prompt, min_val=1, max_val=None):
    try:
        val = int(input(prompt))
        if (max_val is not None and val > max_val) or val < min_val:
            raise ValueError
        return val
    except ValueError:
        print("Invalid input.")
        return None

def class_exists(tutor, subject, schedule):
    if not os.path.exists(CLASS_FILE):
        return False
    with open(CLASS_FILE, 'r') as f:
        return any(
            line.startswith(f"{tutor},{subject},") and schedule in line
            for line in f
        )

def log_error(message):
    with open(ERROR_LOG, 'a') as log:
        log.write(message + "\n")

def login():
    users = load_users()
    for attempt in range(MAX_LOGIN_ATTEMPTS):
        username = input("Enter username: ")
        password = input("Enter password: ")
        for user in users:
            if user[0] == username and user[1] == password:
                print(f"\nLogin successful. Welcome {user[0]}!")
                return user  # This will be a list: [username, password, role]
        print("Invalid credentials. Try again.\n")
    print("Maximum login attempts reached. Exiting...")
    return None




# ------------------------ Admin Features ------------------------
def admin_menu():
    while True:
        print("\n--- Admin Menu ---")
        print("1. Register Tutor")
        print("2. Delete Tutor")
        print("3. View Tutor Assignments")
        print("4. Manage Tutor Assignments")
        print("5. Register Receptionist")
        print("6. Delete Receptionist")
        print("7. View Monthly Income Report")
        print("8. Update Own Profile")
        print("9. View Registered Users")
        print("0. Logout")
        choice = input("Enter your choice: ")
        if choice == '0':
            print("\nLogging off...\n")
            break
        elif choice == '1':
            register_user('tutor')
        elif choice == '2':
            delete_user('tutor')
        elif choice == '3':
            view_tutor_assignments()
        elif choice == '4':
            manage_tutor_assignments()
        elif choice == '5':
            register_user('receptionist')
        elif choice == '6':
            delete_user('receptionist')
        elif choice == '7':
            view_income_report()
        elif choice == '8':
            update_profile('admin')
        elif choice == '9':
            view_registered_users()
        else:
            print("Invalid choice.")

#Register and delete define function that can be applied to different users(tutor,receptionist)

def register_user(role):
    username = input(f"Enter new {role} username: ")
    password = input("Enter password: ")
    save_user(username, password, role)
    print(f"{role.capitalize()} registered successfully.")

def delete_user(role):
    username = input(f"Enter {role} username to delete: ")
    users = load_users()
    with open(USER_FILE, 'w') as f:
        for user in users:
            if user[0] != username or user[2] != role:
                f.write(f"{user[0]},{user[1]},{user[2]}\n")

    print(f"{role.capitalize()} deleted successfully if existed.")



#Define function to view the level and subjects assign to tutors
#Additional features

def view_tutor_assignments():
    if not os.path.exists(SUBJECT_FILE):
        print("No subject assignments found.")
        return

    assignments = {}

    with open(SUBJECT_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) != 3:
                print(f"⚠ Skipping invalid line in subjects.txt: {line.strip()}")
                continue
            tutor, level, subject = parts
            if tutor not in assignments:
                assignments[tutor] = []
            assignments[tutor].append((level, subject))

    print("\n--- Tutor Subject Assignments ---")
    for tutor in assignments:
        print(f"\n👤 Tutor: {tutor}")
        for level, subject in assignments[tutor]:
            print(f"  • {subject.capitalize()} - {level}")



#Define function to manage the level and subjects assign to tutors

def manage_tutor_assignments():
    tutors = [user[0] for user in load_users() if user[2] == 'tutor']
    if not tutors:
        print("❌ No tutors registered yet.")
        return

    print("\nAvailable Tutors:")
    for tutor in tutors:
        print(f" - {tutor}")

    tutor = input("Enter tutor username to manage: ").strip()
    if tutor not in tutors:
        print("❌ Tutor not found.")
        return

    level = input("Enter level (e.g., Form 3): ").strip()

    # Load all assignments
    assignments = []
    if os.path.exists(SUBJECT_FILE):
        with open(SUBJECT_FILE, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 3:
                    assignments.append(parts)

    # Filter current assignments for this tutor and level
    current_subjects = [a[2] for a in assignments if a[0] == tutor and a[1].lower() == level.lower()]
    print(f"\n📚 Current assignments for {tutor} at {level}: {', '.join(current_subjects) if current_subjects else 'None'}")

    print("\nWhat would you like to do?")
    print("1. Add new subject(s)")
    print("2. Replace all subjects")
    print("3. Delete specific subject(s)")
    choice = input("Enter choice (1/2/3): ").strip()

    updated_assignments = [a for a in assignments if not (a[0] == tutor and a[1].lower() == level.lower())]

    if choice == '1':
        # Keep existing assignments
        updated_assignments = assignments.copy()
        new_subjects = input("Enter subject(s) to add (comma separated): ").strip().lower().split(',')
        for subject in new_subjects:
            subject = subject.strip()
            if subject not in current_subjects:
                updated_assignments.append([tutor, level, subject])
                print(f"✅ Added {subject} for {tutor} at {level}.")
            else:
                print(f"⚠ {subject} is already assigned.")

    elif choice == '2':
        # Replace existing assignments
        updated_assignments = [a for a in assignments if not (a[0] == tutor and a[1].lower() == level.lower())]
        new_subjects = input("Enter new subject(s) (comma separated): ").strip().lower().split(',')
        for subject in new_subjects:
            subject = subject.strip()
            updated_assignments.append([tutor, level, subject])
        print(f"✏ Replaced subjects for {tutor} at {level}.")

    elif choice == '3':
        # Delete specific subjects
        updated_assignments = []
        delete_subjects = input("Enter subject(s) to delete (comma separated): ").strip().lower().split(',')
        delete_subjects = [s.strip() for s in delete_subjects]
        for a in assignments:
            if a[0] == tutor and a[1].lower() == level.lower() and a[2] in delete_subjects:
                print(f"🗑 Deleted {a[2]} for {tutor} at {level}.")
                continue
            updated_assignments.append(a)

    else:
        print("❌ Invalid choice.")
        return


    # Save updated assignments
    with open(SUBJECT_FILE, 'w') as f:
        for t, l, s in updated_assignments:
            f.write(f"{t},{l},{s}\n")



#Define function to view monthly income report for tutors

def view_income_report():
    if not os.path.exists(PAYMENT_FILE):
        print("No payment data found.")
        return

    report = {}

    with open(PAYMENT_FILE, 'r') as f:
        for line in f:
            parts = [p.strip() for p in line.strip().split(',')]
            # Handle malformed lines
            if len(parts) < 3 or not parts[-1].replace('.', '', 1).isdigit():
                continue

            # Support both 3 or 4-field formats
            if len(parts) == 4:
                student, level, subject, amount = parts
            else:
                level, subject, amount = parts[-3:]
                student = "Unknown"

            key = (level.upper(), subject.upper())
            if key not in report:
                report[key] = {'total': 0.0, 'students': set()}

            report[key]['total'] += float(amount)
            if student != "Unknown":
                report[key]['students'].add(student)

    if not report:
        print("No valid payment data found.")
        return

    print("\n--- Monthly Income Report (Per Person Basis) ---")
    for (level, subject), data in report.items():
        total = data['total']
        count = len(data['students'])
        avg = total / count if count > 0 else 0
        print(f"Level: {level}, Subject: {subject} => RM {total:.2f} from {count} student(s) (Avg: RM {avg:.2f})")


#Define function to update admin profile

def update_profile(role):
    users = load_users()
    uname = input("Current username: ")
    pwd = input("Current password: ")
    for i, user in enumerate(users):
        if user[0] == uname and user[1] == pwd and user[2] == role:
            new_uname = input("New username: ")
            new_pwd = input("New password: ")
            users[i] = [new_uname, new_pwd, role]
            with open(USER_FILE, 'w') as f:
                for u in users:
                    f.write(f"{u[0]},{u[1]},{u[2]}\n")
            print("Profile updated.")
            return
    print("Invalid credentials.")


#Define function to view all registered users in the system (admin,receptionist,tutor,student)

def view_registered_users():
    users = load_users()
    if not users:
        print("No users found.")
        return

    print("\n--- Registered Users ---")
    roles = ['admin', 'receptionist', 'tutor', 'student']
    for role in roles:
        print(f"\n{role.capitalize()}s:")
        for user in users:
            if user[2] == role:
                print(f"  Username: {user[0]}")



# ------------------------ Receptionist Features ------------------------
def receptionist_menu():
    while True:
        print("\n--- Receptionist Menu ---")
        print("1. Register Student")
        print("2. Update Subject Enrollment")
        print("3. Accept Payment")
        print("4. Delete Student")
        print("5. Update Own Profile")
        print("6. Manage Student Requests")
        print("0. Logout")
        choice = input("Enter your choice: ")
        if choice == '0':
            break
        elif choice == '1':
            register_student()
        elif choice == '2':
            update_student_subjects()
        elif choice == '3':
            accept_payment()
        elif choice == '4':
            delete_student()
        elif choice == '5':
            update_profile('receptionist')
        elif choice == '6':
            manage_student_requests()
        else:
            print("Invalid choice.")

def register_student():
    name = input("Student name: ")
    ic = input("IC/Passport: ")
    email = input("Email: ")
    phone = input("Phone: ")
    address = input("Address: ")
    level = input("Level(e.g.Form 5): ")
    subjects = input("Subjects(;seperated): ")
    month = input("Enrolled Date(JAN 2025): ")

    # Check for existing username
    users = load_users()
    existing_usernames = [user[0] for user in users]  # username is at index 0
    if name in existing_usernames:
        print("A user with this name already exists. Please use a unique name for the username.")
        return

    # Save student info
    with open(STUDENT_FILE, 'a') as f:
        f.write(f"{name},{ic},{email},{phone},{address},{level},{subjects},{month}\n")

    # Create login credentials (username = name, password = IC)
    save_user(name, ic, "student")
    print(f"Student registered successfully.")
    print(f"Login Credentials -> Username: {name} | Password: {ic}")

def update_student_subjects():
    with open(STUDENT_FILE, 'r') as f:
        students = f.readlines()

    if not students:
        print("No students found.")
        return

    print("\n--- Registered Students ---")
    for i, line in enumerate(students):
        parts = line.strip().split(',')
        if len(parts) < 2:
            print(f"⚠️ Skipping malformed line: {line.strip()}")
            continue
        print(f"{i+1}. {parts[0]} (IC: {parts[1]})")


    try:
        choice = int(input("Enter the number of the student to update (0 to cancel): "))
        if choice == 0:
            print("Update cancelled.")
            return
        if 1 <= choice <= len(students):
            index = choice - 1
            student_parts = students[index].strip().split(',')
            print(f"Current subjects: {student_parts[6]}")
            new_subjects = input("Enter new subjects (comma-separated): ")
            student_parts[6] = new_subjects
            students[index] = ','.join(student_parts) + '\n'
        else:
            print("Invalid selection.")
            return
    except ValueError:
        print("Invalid input.")
        return

    with open(STUDENT_FILE, 'w') as f:
        f.writelines(students)

    print("Subjects updated successfully.")

    
def accept_payment():
    if not os.path.exists(STUDENT_FILE):
        print("No student records found.")
        return

    with open(STUDENT_FILE, 'r') as f:
        students = f.readlines()  

    if not students:
        print("No students found.")
        return

    print("\n--- Registered Students ---")
    for i, line in enumerate(students):
        parts = line.strip().split(',')
        print(f"{i+1}. {parts[0]} (Level: {parts[5]})")

    try:
        choice = int(input("Enter the number of the student to record payment for: "))
        if choice < 1 or choice > len(students):
            print("Invalid selection.")
            return
    except ValueError:
        print("Invalid input.")
        return

    selected = students[choice - 1].strip().split(',')  
    student_username = selected[0]
    level = selected[5]
    subjects = selected[6].split(';')

    print(f"Selected Student: {student_username} | Level: {level}")
    print("Subjects enrolled:")
    for idx, subject in enumerate(subjects, 1):
        print(f"  {idx}. {subject.strip()}")

    subject_choice = input("Enter subject number to record payment for: ").strip()
    try:
        subject_index = int(subject_choice) - 1
        if 0 <= subject_index < len(subjects):
            subject = subjects[subject_index].strip()
        else:
            print("❌ Invalid subject selection.")
            return
    except ValueError:
        print("❌ Please enter a valid number.")
        return

    amount = input("Enter amount paid: ").strip()

    try:
        float(amount)  # Validate amount before saving
    except ValueError:
        print("❌ Invalid amount entered. Payment not recorded.")
        return

    with open(PAYMENT_FILE, 'a') as f:
        f.write(f"{student_username},{level},{subject},{amount}\n")

    with open("receipts.txt", 'a') as r:
        r.write(f"{student_username},{level},{subject},{amount}\n")

    print("\n🧾 --- RECEIPT ---")
    print(f"Student: {student_username}")
    print(f"Level: {level}")
    print(f"Subject: {subject}")
    print(f"Amount Paid: RM{amount}")
    print("Status: PAID")
    print("Thank you for your payment!")
    print("------------------------")

    
def delete_student():
    with open(STUDENT_FILE, 'r') as f:
        students = f.readlines()

    if not students:
        print("No students found.")
        return

    print("\n--- Registered Students ---")
    for i, line in enumerate(students):
        parts = line.strip().split(',')
        print(f"{i+1}. {parts[0]} (IC: {parts[1]})")

    try:
        choice = int(input("Enter the number of the student to delete (0 to cancel): "))
        if choice == 0:
            print("Deletion cancelled.")
            return
        if 1 <= choice <= len(students):
            deleted_line = students.pop(choice - 1)
            print(f"Deleted student: {deleted_line.strip().split(',')[0]}")
        else:
            print("Invalid selection.")
            return
    except ValueError:
        print("Invalid input.")
        return

    with open(STUDENT_FILE, 'w') as f:
        f.writelines(students)

    # Also remove from users.txt
    student_username = deleted_line.strip().split(',')[0]
    users = load_users()
    with open(USER_FILE, 'w') as f:
        for user in users:
            if user[0] != student_username or user[2] != 'student':
                f.write(f"{user[0]},{user[1]},{user[2]}\n")

    print("Student record deleted successfully.")


def manage_student_requests():
    print("\n--- Student Change Requests ---")
    requests = []
    with open(REQUEST_FILE, 'r') as f:
        for line in f:
            name, request, status = line.strip().split(',')
            requests.append((name, request, status))

    for i, (name, request, status) in enumerate(requests):
        print(f"{i+1}. {name} - {request} [{status}]")

    choice = int(input("Enter request number to approve/reject (0 to skip): "))
    if choice == 0 or choice > len(requests):
        return

    action = input("Approve (A) or Reject (R)? ").strip().upper()
    if action not in ['A', 'R']:
        print("Invalid action.")
        return

    requests[choice - 1] = (requests[choice - 1][0], requests[choice - 1][1], "Approved" if action == 'A' else "Rejected")

    with open(REQUEST_FILE, 'w') as f:
        for r in requests:
            f.write(f"{r[0]},{r[1]},{r[2]}\n")

    print("Request status updated.")


# ------------------------ Tutor Features ------------------------
def tutor_menu(tutor_name): 
    while True:
        print("\n--- Tutor Menu ---")
        print("1. Add Class")
        print("2. Update Class")
        print("3. Delete Class")
        print("4. View Enrolled Students")
        print("5. View My Classes and Schedule")
        print("6. View Assigned Subjects")
        print("7. View Class Summary")           
        print("8. Add Student Notes")            
        print("9. View Student Notes")          
        print("10. Contact Admin / Receptionist")
        print("11. Update Own Profile")
        print("0. Logout")
        choice = input("Enter your choice: ")
        
        if choice == '0':
            break
        elif choice == '1':
            add_class(tutor_name)
        elif choice == '2':
            update_class(tutor_name)
        elif choice == '3':
            delete_class(tutor_name)
        elif choice == '4':
            view_students()
        elif choice == '5':
            view_my_classes(tutor_name)
        elif choice == '6':
            view_assigned_subjects(tutor_name)
        elif choice == '7':
            view_class_summary(tutor_name)
        elif choice == '8':
            add_student_note(tutor_name)       
        elif choice == '9':
            view_student_notes(tutor_name)         
        elif choice == '10':
            send_tutor_message(tutor_name)       
        elif choice == '11':
            update_profile('tutor')
        else:
            print("Invalid choice.")

def view_class_summary(tutor):
    if not os.path.exists(CLASS_FILE):
        print("No classes found.")
        return

    total_classes = 0
    total_students = 0
    total_income = 0.0
    keys = []         
    counts = []       
    incomes = []      

    
    tutor_classes = []
    with open(CLASS_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) == 5 and parts[0] == tutor:
                tutor_classes.append(parts)

    if not tutor_classes:
        print("You have no classes.")
        return

    
    student_data = []
    if os.path.exists(STUDENT_FILE):
        with open(STUDENT_FILE, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) >= 7:
                    student_data.append(parts)

    for cls in tutor_classes:
        _, level, subject, charge_str, _ = cls
        charge = float(charge_str)
        subject_key = subject.lower().strip()
        level_key = level.strip()
        student_count = 0

        for student in student_data:
            stu_level = student[5].strip()
            subjects = [s.strip().lower() for s in student[6].split(';')]
            if level_key.lower() == stu_level.lower() and subject_key in subjects:
                student_count += 1

        class_income = student_count * charge
        total_classes += 1
        total_students += student_count
        total_income += class_income

        # Check if key already exists
        found = False
        for i in range(len(keys)):
            if keys[i][0] == subject_key and keys[i][1] == level_key:
                counts[i] += student_count
                incomes[i] += class_income
                found = True
                break
        if not found:
            keys.append((subject_key, level_key))
            counts.append(student_count)
            incomes.append(class_income)

    print("\n--- Class Summary (Based on Enrolled Students) ---")
    for i in range(len(keys)):
        subject, level = keys[i]
        print(f"{subject.capitalize()} - {level}: {counts[i]} student(s), RM{incomes[i]:.2f}")

    print(f"\nTotal Classes: {total_classes}")
    print(f"Total Students: {total_students}")
    print(f"Estimated Monthly Income (Per Person Basis): RM{total_income:.2f}")

def add_student_note(tutor):
    student = input("Enter student name: ").strip()
    subject = input("Subject: ").strip().lower()
    note = input("Enter note: ").strip()

    with open(NOTE_FILE, 'a') as f:
        f.write(f"{tutor},{student},{subject},{note}\n")
    print("Note saved successfully.")

def view_assigned_subjects(tutor_name):
    print("\n--- Assigned Subjects ---")
    found = False
    if os.path.exists(SUBJECT_FILE):
        with open(SUBJECT_FILE, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) != 3:
                    continue  
                t, level, subject = parts
                if t == tutor_name:
                    found = True
                    print(f"Level: {level} | Subject: {subject}")
    if not found:
        print("You are not assigned to any subjects yet.")

def view_student_notes(tutor):
    if not os.path.exists(NOTE_FILE):
        print("No notes found.")
        return

    print("\n--- Your Student Notes ---")
    with open(NOTE_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',', 3)
            if len(parts) != 4:
                continue  
            t, student, subject, note = parts
            if t == tutor:
                print(f"{student} ({subject.capitalize()}): {note}")


MESSAGE_FILE = "messages.txt"

def send_tutor_message(tutor):
    recipient = input("To (Admin/Receptionist): ").strip().capitalize()
    message = input("Enter your message: ").strip()
    role = "Tutor"  

    with open(MESSAGE_FILE, 'a') as f:
        f.write(f"{tutor} ({role}),To:{recipient},{message}\n")

    print("📬 Message sent successfully!")

def check_messages(role):
    if not os.path.exists(MESSAGE_FILE):
        return

    role = role.lower()
    unread = []
    read = []

    with open(MESSAGE_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',', 2)
            if len(parts) != 3:
                # Just skip silently if malformed
                continue
            sender, to_field, msg = parts
            if f"To:{role.capitalize()}" in to_field:
                unread.append((sender, msg))
            else:
                read.append(line.strip())

    # Show unread messages
    if unread:
        print(f"\n📬 You have {len(unread)} new message(s):")
        for sender, msg in unread:
            print(f"From {sender}: {msg}")


    # Move read messages to read_messages.txt
    if unread:
        with open("read_messages.txt", 'a') as rf:
            for sender, msg in unread:
                rf.write(f"{sender},To:{role.capitalize()},{msg}\n")

        # Rewrite messages.txt without the ones just read
        with open(MESSAGE_FILE, 'w') as f:
            for line in read:
                f.write(line + '\n')



def add_class(tutor):
    # Load tutor's assigned (level, subject) pairs
    assigned = []
    if os.path.exists(SUBJECT_FILE):
        with open(SUBJECT_FILE, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 3:
                    t, level, subject = parts
                    if t == tutor:
                        assigned.append((level, subject))

    if not assigned:
        print("❌ You are not assigned to any subjects yet. Please contact admin.")
        return

    # Display assigned options
    print("\n📚 Assigned Subjects & Levels:")
    for idx, (level, subject) in enumerate(assigned, 1):
        print(f"{idx}. {subject.capitalize()} - {level}")

    # Select subject & level
    choice = input_number("Choose a subject and level by number: ", 1, len(assigned))
    if choice is None:
        return

    level, subject = assigned[choice - 1]
    suggested_charge = f"RM{get_suggested_charge(subject)}"

    print(f"💰 Suggested charge for {subject.capitalize()} is {suggested_charge}")
    charges = input(f"Enter charges (or press Enter to use {suggested_charge}): ").strip()
    if charges == "":
       charges = str(get_suggested_charge(subject))

    schedule = input("📅 Enter schedule (e.g. Mon 9AM): ")

    if class_exists(tutor, subject, schedule):
        print("⚠️ A class with this subject and schedule already exists.")
        return

    with open(CLASS_FILE, 'a') as f:
        f.write(f"{tutor},{level},{subject},{charges},{schedule}\n")

    print(f"✅ Class for {subject.capitalize()} ({level}) added successfully.")


def update_class(tutor):
    with open(CLASS_FILE, 'r') as f:
        lines = [line.strip() for line in f.readlines()]
    tutor_classes = [line for line in lines if line.startswith(tutor + ",")]

    if not tutor_classes:
        print("No classes found for this tutor.")
        return

    print("\n--- Your Classes ---")
    valid_indices = []
    for idx, line in enumerate(tutor_classes, 1):
        parts = line.split(',')
        if len(parts) != 5:
            print(f"{idx}. ⚠ Invalid class entry: {line}")
            continue
        _, level, subject, charge, schedule = parts
        print(f"{idx}. Subject: {subject.capitalize()}, Level: {level}, Charges: RM{charge}, Schedule: {schedule}")
        valid_indices.append((idx, line, level, subject))  

    try:
        choice = int(input("\nEnter the number of the class to update: "))
        match = next((item for item in valid_indices if item[0] == choice), None)
        if not match:
            print("Invalid choice.")
            return
    except ValueError:
        print("Invalid input.")
        return

    _, selected_line, level, subject = match

    new_charges = input("Enter new charges: ").strip()
    new_schedule = input("Enter new schedule: ").strip()

    updated_line = f"{tutor},{level},{subject},{new_charges},{new_schedule}"

    
    lines = [updated_line if line == selected_line else line for line in lines]

    with open(CLASS_FILE, 'w') as f:
        for line in lines:
            f.write(line + '\n')

    print("✅ Class updated successfully.")


def view_my_classes(tutor_name):
    print("\n--- My Classes and Schedule (Grouped by Level) ---")
    
    levels = []
    class_details = []  

    if not os.path.exists(CLASS_FILE):
        print("No class records found.")
        return

    with open(CLASS_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) == 5 and parts[0] == tutor_name:
                _, level, subject, charge, schedule = parts
                found = False
                for i in range(len(levels)):
                    if levels[i] == level:
                        class_details[i].append((subject, charge, schedule))
                        found = True
                        break
                if not found:
                    levels.append(level)
                    class_details.append([(subject, charge, schedule)])

    if not levels:
        print("You have no classes yet.")
        return

    def level_key(level):
        import re
        match = re.search(r'\\d+', level)
        return int(match.group()) if match else 0

    
    sorted_indices = sorted(range(len(levels)), key=lambda i: level_key(levels[i]))

    for idx in sorted_indices:
        print(f"\nLevel: {levels[idx]}")
        for subject, charge, schedule in class_details[idx]:
            print(f" - {subject.capitalize()} | RM{charge} | Schedule: {schedule}")


def delete_class(tutor):
    subject_levels = {}
    if os.path.exists(SUBJECT_FILE):
        with open(SUBJECT_FILE, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) != 3:
                    print(f"⚠️ Skipping invalid line in subjects.txt: {line.strip()}")
                    continue
                t, level, subject = parts
                if t == tutor:
                    subject_levels[subject.strip().lower()] = level.strip()

    
    with open(CLASS_FILE, 'r') as f:
        lines = [line.strip() for line in f.readlines()]

    tutor_classes = [line for line in lines if line.startswith(tutor + ",")]

    if not tutor_classes:
        print("No classes found for this tutor.")
        return

    print("\n--- Your Classes ---")
    for idx, line in enumerate(tutor_classes, 1):
        parts = line.strip().split(',')
        if len(parts) != 5:
            print(f"⚠️ Skipping invalid line in classes.txt: {line}")
            continue  
        _, level, subject, charge, schedule = parts
        subject_clean = subject.strip().lower()
        level = subject_levels.get(subject_clean, level)
        print(f"{idx}. Subject: {subject.capitalize()}, Level: {level}, Charges: RM{charge}, Schedule: {schedule}")

    try:
        choice = int(input("\nEnter the number of the class to delete: "))
        if choice < 1 or choice > len(tutor_classes):
            print("Invalid choice.")
            return
    except ValueError:
        print("Invalid input.")
        return

    selected_line = tutor_classes[choice - 1]
    updated_lines = [line for line in lines if line != selected_line]

    with open(CLASS_FILE, 'w') as f:
        for line in updated_lines:
            f.write(line + '\n')

    print("✅ Class deleted successfully.")



def view_students():
    subject_input = input("Enter subject to view students: ").strip().lower()
    
    levels = []
    students_per_level = []

    if not os.path.exists(STUDENT_FILE):
        print("No student data found.")
        return

    with open(STUDENT_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) < 7:
                continue
            name = parts[0].strip()
            level = parts[5].strip()
            subjects = [s.strip().lower() for s in parts[6].split(';')]
            if subject_input in subjects:
                found = False
                for i in range(len(levels)):
                    if levels[i] == level:
                        students_per_level[i].append(name)
                        found = True
                        break
                if not found:
                    levels.append(level)
                    students_per_level.append([name])

    if not levels:
        print("No students found for this subject.")
        return

    def level_key(level):
        import re
        match = re.search(r'\\d+', level)
        return int(match.group()) if match else 0

    sorted_indices = sorted(range(len(levels)), key=lambda i: level_key(levels[i]))

    print(f"\n--- Students Enrolled in '{subject_input.capitalize()}' ---")
    for idx in sorted_indices:
        print(f"\nLevel: {levels[idx]}")
        for student in students_per_level[idx]:
            print(f" - {student}")


# ------------------------ Student Features ------------------------
def student_menu(username):
    while True:
        print("\n--- Student Dashboard ---")
        print(f"Logged in as: {username}")
        print("1. View Class Schedule")
        print("2. Send Change Request")
        print("3. Delete Request")
        print("4. View Payment Status")
        print("5. View Request Status")  
        print("6. View Receipts")
        print("7. Update Own Profile")
        print("0. Logout")
        choice = input("Enter your choice: ")
        if choice == '0':
            break
        elif choice == '1':
            view_schedule(username)
        elif choice == '2':
            send_change_request(username)
        elif choice == '3':
            delete_request(username)
        elif choice == '4':
            view_payment_status(username)
        elif choice == '5':
            view_request_status(username)
        elif choice == '6':
            view_receipts(username)
        elif choice == '7':
            update_student_profile(username)
        else:
            print("Invalid choice.")

# View Schedule

def view_schedule(username):
    subjects = []
    with open(STUDENT_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if username.strip().lower() == parts[0].strip().lower():
                subjects = [s.strip().lower() for s in parts[6].split(';')]
                break

    if not subjects:
        print("No enrolled subjects found.")
        return

    print("\n--- Your Class Schedule ---")
    found = False
    with open(CLASS_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if len(parts) != 5:
                continue  # Skip malformed lines
            tutor, level, subject, charges, schedule = parts
            if subject.strip().lower() in subjects:
                print(f"Subject: {subject.capitalize()} | Tutor: {tutor} | Charges: RM{charges} | Schedule: {schedule}")
                found = True

    if not found:
        print("❌ No matching class schedule found.")


# Send Request

def send_change_request(username):
    print("\n--- Send Subject Change/Drop Request ---")
    request = input("Enter your request (e.g., Change subject from Math to Science or Drop History): ")
    with open(REQUEST_FILE, 'a') as f:
        f.write(f"{username},{request},Pending\n")
    print("🎉Request sent successfully to receptionist!")
    

# Delete Request

def delete_request(username):
    requests = []
    with open(REQUEST_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if parts[0] == username and parts[2] == "Pending":
                requests.append((parts[0], parts[1], parts[2]))

    if not requests:
        print("No pending requests found.")
        return

    print("\nYour Pending Requests:")
    for i, (name, req, status) in enumerate(requests):
        print(f"{i+1}. {req} [{status}]")

    try:
        choice = int(input("Enter the number of the request to delete: "))
        if choice < 1 or choice > len(requests):
            print("Invalid selection.")
            return
        to_delete = requests[choice - 1]
    except ValueError:
        print("Invalid input.")
        return

    # Rewrite file without the selected request
    updated_lines = []
    with open(REQUEST_FILE, 'r') as f:
        for line in f:
            if line.strip() != f"{to_delete[0]},{to_delete[1]},{to_delete[2]}":
                updated_lines.append(line)

    with open(REQUEST_FILE, 'w') as f:
        for line in updated_lines:
            f.write(line)

    print("Request deleted successfully.")


# Payment Status

def view_payment_status(username):
    enrolled_subjects = []

    with open(STUDENT_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if parts[0].lower() == username.lower() and len(parts) >= 7:
                enrolled_subjects = [s.strip().lower() for s in parts[6].split(';')]
                break

    if not enrolled_subjects:
        print("No enrolled subjects found.")
        return

    # Prepare subject list and initialize charges and payments
    subjects = []
    charges = []
    paid = []

    # Load charges from class file
    if os.path.exists(CLASS_FILE):
        with open(CLASS_FILE, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) != 5:
                    continue
                _, _, subject, charge, _ = parts
                subject = subject.strip().lower()
                if subject in enrolled_subjects:
                    found = False
                    for i in range(len(subjects)):
                        if subjects[i] == subject:
                            found = True
                            break
                    if not found:
                        try:
                            subjects.append(subject)
                            charges.append(float(charge))
                            paid.append(0.0)
                        except ValueError:
                            print(f"⚠️ Invalid charge found for subject '{subject}'")

    # Load payments made
    if os.path.exists(PAYMENT_FILE):
        with open(PAYMENT_FILE, 'r') as f:
            for line in f:
                parts = line.strip().split(',')
                if len(parts) == 4:
                    paid_user, _, subject, amount = parts
                    subject = subject.strip().lower()
                    if paid_user.lower() == username.lower():
                        for i in range(len(subjects)):
                            if subjects[i] == subject:
                                try:
                                    paid[i] += float(amount)
                                except ValueError:
                                    print(f"⚠️ Skipping invalid amount: '{amount}' for subject '{subject}'")
                                break

    print("\n--- Payment Summary ---")
    print(f"{'Subject':<12}{'Charge':>10}  {'Paid':>10}  {'Balance':>10}")
    print("-" * 44)

    total_due = 0
    total_paid = 0

    for i in range(len(subjects)):
        subj = subjects[i]
        chg = charges[i]
        pmt = paid[i]
        balance = chg - pmt
        total_due += chg
        total_paid += pmt
        print(f"{subj.upper():<12}RM {chg:>7.2f}  RM {pmt:>7.2f}  RM {balance:>7.2f}")

    total_balance = total_due - total_paid

    print("\nTotal Charges: RM {:.2f}".format(total_due))
    print("Total Paid: RM {:.2f}".format(total_paid))
    print("Balance Remaining: RM {:.2f}".format(total_balance))

    all_paid = True
    for i in range(len(subjects)):
        if paid[i] < charges[i]:
            all_paid = False
            break

    if all_paid:
        print("✅ All subjects are fully paid. Thank you!")
    else:
        print("⚠️ Payment pending. Please settle the balance.")


    
# View Request Status

def view_request_status(username):
    found = False
    print("\n--- Your Subject Change Requests ---")
    with open(REQUEST_FILE, 'r') as f:
        for line in f:
            name, request, status = line.strip().split(',')
            if name == username:
                found = True
                print(f"Request: {request} | Status: {status}")
    if not found:
        print("No requests found.")


# Update Profile

def update_student_profile(username):
    # Update login credentials in users.txt
    users = load_users()
    for i, user in enumerate(users):
        if user[0] == username and user[2] == 'student':
            print("Update Login Info:")
            new_username = input("New username: ")
            new_password = input("New password: ")
            users[i] = [new_username, new_password, 'student']  
            with open(USER_FILE, 'w') as f:
                for u in users:
                    f.write(f"{u[0]},{u[1]},{u[2]}\n")  
            break

   # Update profile info in students.txt
    updated_lines = []
    with open(STUDENT_FILE, 'r') as f:
        for line in f:
            parts = line.strip().split(',')
            if parts[0] == username:
                print("Update Profile Info:")
                parts[0] = new_username  # Update name
                parts[2] = input("New email: ")
                parts[3] = input("New phone: ")
                parts[4] = input("New address: ")
                updated_lines.append(','.join(parts) + '\n')
            else:
                updated_lines.append(line)

    with open(STUDENT_FILE, 'w') as f:
        f.writelines(updated_lines)

    print("Profile updated.")

# View Receipts

def view_receipts(username):
    print("\n--- Your Payment Receipts ---")
    if not os.path.exists("receipts.txt"):
        print("No receipts found.")
        return

    found = False
    with open("receipts.txt", 'r') as f:
        for line in f:
            user, level, subject, amount = line.strip().split(',')
            if user == username:
                print(f"Level: {level} | Subject: {subject} | Paid: RM{amount}")
                found = True

    if not found:
        print("You have no receipts yet.")


# ------------------------ Main Program ------------------------
def main():
    while True:
        print("Welcome to Brilliant Tuition Centre Management System")
        user = login()
        if not user:
            break

        role = user[2]         # index 2 = role
        username = user[0]     # index 0 = username
        check_messages(role)

        if role == 'admin':
            admin_menu()
        elif role == 'receptionist':
            receptionist_menu()
        elif role == 'tutor':
            tutor_menu(username)
        elif role == 'student':
            student_menu(username)
        else:
            print("Invalid user role.")

            
if __name__ == "__main__":
    main()

