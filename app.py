import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date

from employee import Employee, Counsellor, Trainer, EmployeeManager
from client import ClientManager

st.set_page_config(
    page_title="Employee Management System",
    page_icon="👨‍💼",
    layout="wide"
)

# Algate brand colors, based on the supplied logo reference.
st.markdown(
    """
    <style>
    :root {
        --algate-indigo: #302b69;
        --algate-red: #e31e24;
        --algate-canvas: #f2f5f7;
        --algate-ink: #20243a;
    }
    .stApp { background: var(--algate-canvas); color: var(--algate-ink); }
    .stApp, .stApp p, .stApp label, .stApp [data-testid="stMarkdownContainer"] {
        color: var(--algate-ink);
    }
    [data-testid="stSidebar"] { background: #ffffff; border-right: 1px solid #e2e6eb; }
    [data-testid="stSidebar"] > div:first-child { padding-top: 1.2rem; }
    [data-testid="stSidebar"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] {
        color: var(--algate-ink) !important;
    }
    [data-testid="stSidebar"] [data-testid="stSelectbox"] label,
    [data-testid="stSidebar"] [data-testid="stSelectbox"] label p {
        color: var(--algate-indigo) !important;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] > div {
        background: #ffffff !important; border-color: #cfd3df !important;
    }
    [data-baseweb="input"] > div,
    [data-baseweb="textarea"] > div,
    [data-testid="stNumberInput"] [data-baseweb],
    [data-testid="stTextInput"] [data-baseweb] {
        background: #ffffff !important; border-color: #cfd3df !important;
    }
    [data-baseweb="input"] input,
    [data-baseweb="textarea"] textarea,
    [data-baseweb="select"] input,
    [data-testid="stNumberInput"] input,
    [data-testid="stTextInput"] input {
        color: var(--algate-ink) !important;
        -webkit-text-fill-color: var(--algate-ink) !important;
        background: #ffffff !important;
    }
    [data-baseweb="input"] input::placeholder,
    [data-baseweb="textarea"] textarea::placeholder {
        color: #71758a !important; -webkit-text-fill-color: #71758a !important;
        opacity: 1;
    }
    [data-testid="stSidebar"] [data-baseweb="select"] *,
    [data-baseweb="popover"] [role="option"] {
        color: var(--algate-indigo) !important;
    }
    [data-baseweb="popover"] [role="option"] { background: #ffffff !important; }
    [data-baseweb="popover"] [role="option"]:hover,
    [data-baseweb="popover"] [aria-selected="true"] {
        background: #f2f0fa !important;
    }
    h1, h2, h3 { color: var(--algate-indigo); }
    [data-testid="stMetric"] {
        background: #ffffff; border: 1px solid #e4e7ed; border-radius: 14px;
        padding: 18px 20px; box-shadow: 0 3px 12px rgba(48, 43, 105, .05);
    }
    [data-testid="stMetricLabel"] { color: #64677c; }
    [data-testid="stMetricValue"] { color: var(--algate-indigo); }
    [data-testid="stDataFrame"] *, [data-testid="stTable"] * {
        color: var(--algate-ink) !important;
    }
    [data-testid="stDataFrame"] button { color: var(--algate-indigo) !important; }
    .stButton > button, [data-testid="stFormSubmitButton"] > button {
        background: var(--algate-indigo); color: #ffffff; border: 0;
        border-radius: 9px; font-weight: 600;
    }
    .stButton > button *,
    [data-testid="stFormSubmitButton"] > button * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }
    .stButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
        background: var(--algate-red); color: #ffffff; border-color: var(--algate-red);
    }
    .stButton > button:hover *,
    [data-testid="stFormSubmitButton"] > button:hover * {
        color: #ffffff !important;
        -webkit-text-fill-color: #ffffff !important;
    }
    [data-testid="stAlert"] {
        background: #fff1f1 !important; border: 1px solid #e8b7b7 !important;
        border-radius: 10px;
    }
    [data-testid="stAlert"] *,
    [data-testid="stAlert"] p {
        color: #7d1c24 !important;
        -webkit-text-fill-color: #7d1c24 !important;
    }
    [data-testid="stDataFrame"] { border: 1px solid #e4e7ed; border-radius: 12px; }
    .dashboard-hero {
        position: relative; overflow: hidden; padding: 28px 32px; margin: 4px 0 24px;
        border-radius: 20px; color: #ffffff;
        background: linear-gradient(118deg, #302b69 0%, #49418f 68%, #e31e24 150%);
        box-shadow: 0 12px 28px rgba(48, 43, 105, .18);
    }
    .dashboard-hero:after {
        content: ''; position: absolute; width: 190px; height: 190px; right: -35px; top: -95px;
        border-radius: 50%; border: 25px solid rgba(255,255,255,.10);
    }
    .dashboard-hero .eyebrow { color: #e6e3ff; font-size: .78rem; font-weight: 700; letter-spacing: .13em; }
    .dashboard-hero h2 { color: #ffffff; margin: 6px 0; font-size: 1.8rem; }
    .dashboard-hero p { color: #f0efff; margin: 0; }
    .department-card {
        background: #ffffff; border: 1px solid #e4e7ed; border-radius: 15px;
        padding: 17px 18px; box-shadow: 0 4px 14px rgba(48,43,105,.05);
        min-height: 118px;
    }
    .department-card .dept-name { color: #62657b; font-size: .9rem; font-weight: 600; }
    .department-card .dept-count { color: #302b69; font-size: 1.65rem; font-weight: 750; margin: 4px 0 12px; }
    .department-card .dept-track { height: 7px; background: #eeedf5; border-radius: 99px; overflow: hidden; }
    .department-card .dept-fill { height: 100%; border-radius: 99px; background: linear-gradient(90deg,#302b69,#e31e24); }
    .department-empty { background:#fff; border:1px dashed #cfd3df; border-radius:14px; padding:18px; color:#64677c; }
    .app-heading {
        display:flex; align-items:center; justify-content:space-between; gap:20px;
        background:#ffffff; border:1px solid #e4e7ed; border-left:6px solid #e31e24;
        border-radius:16px; padding:18px 24px; margin:2px 0 24px;
        box-shadow:0 5px 18px rgba(48,43,105,.06);
    }
    .app-heading .heading-kicker {
        color:#e31e24; font-size:.72rem; font-weight:800; letter-spacing:.15em;
        text-transform:uppercase; margin:0 0 3px;
    }
    .app-heading h1 { color:#302b69; font-size:1.75rem; line-height:1.2; margin:0; }
    .app-heading .heading-subtitle { color:#64677c; margin:5px 0 0; font-size:.95rem; }
    .app-heading-mark {
        display:flex; align-items:center; justify-content:center; flex:none;
        flex-direction:column; gap:5px; width:52px; height:52px;
    }
    .app-heading-mark span { display:block; width:36px; height:14px; }
    .app-heading-mark .mark-red { background:#e31e24; }
    .app-heading-mark .mark-indigo { background:#302b69; }
    @media (max-width: 600px) {
        .app-heading { padding:15px 17px; }
        .app-heading h1 { font-size:1.35rem; }
        .app-heading-mark { width:42px; height:42px; }
        .app-heading-mark span { width:30px; height:12px; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

logo_path = Path(__file__).parent / "assets" / "algate_logo.svg"
st.sidebar.image(str(logo_path), width=190)
st.sidebar.markdown("<div style='height: 12px'></div>", unsafe_allow_html=True)

# Initialize employee manager
if "manager" not in st.session_state:
    st.session_state.manager = EmployeeManager()

manager = st.session_state.manager
manager.ensure_schema()
if "client_manager" not in st.session_state:
    st.session_state.client_manager = ClientManager()
client_manager = st.session_state.client_manager

st.markdown(
    """
    <header class="app-heading">
      <div>
        <p class="heading-kicker">Algate · Team workspace</p>
        <h1>Employee Management System</h1>
        <p class="heading-subtitle">Study Abroad &amp; English Training Institute</p>
      </div>
      <div class="app-heading-mark" aria-label="Algate logo symbol">
        <span class="mark-red"></span>
        <span class="mark-indigo"></span>
      </div>
    </header>
    """,
    unsafe_allow_html=True,
)

# Grouped navigation keeps the full feature set easy to scan.
navigation_groups = {
    "Overview": ["Dashboard"],
    "People": ["Employees", "Search & Filter", "Add Employee", "Update Employee", "Delete Employee"],
    "Client Services": ["Client Directory", "Add Client", "Update Client"],
    "Time & Leave": ["Attendance", "Leave Management"],
    "Payroll": ["Payroll"],
    "Goals & Logs": ["Tasks & Goals", "Activity Log"],
}
st.sidebar.markdown("#### Workspace")
workspace = st.sidebar.radio(
    "Workspace", list(navigation_groups), label_visibility="collapsed", key="navigation_workspace"
)
page_options = navigation_groups[workspace]
if st.session_state.get("navigation_page") not in page_options:
    st.session_state["navigation_page"] = page_options[0]
st.sidebar.markdown("#### Pages")
menu = st.sidebar.radio(
    "Pages", page_options, label_visibility="collapsed", key="navigation_page"
)
employees = manager.get_all_employees()
employee_labels = {f"{emp.emp_id} — {emp.name}": emp.emp_id for emp in employees}
employee_names = {emp.emp_id: emp.name for emp in employees}
all_rows = [emp.display_details() for emp in employees]
client_labels = {f"{client.client_id} — {client.name}": client.client_id for client in client_manager.clients}


def csv_download(frame, label, filename, key):
    st.download_button(label, frame.to_csv(index=False).encode("utf-8-sig"),
                       file_name=filename, mime="text/csv", key=key)


def attendance_frame(records=None):
    rows = [(record.as_dict()) for record in (records if records is not None else manager.attendance)]
    frame = pd.DataFrame(rows)
    if not frame.empty:
        frame.insert(2, "Employee", frame["Employee ID"].map(employee_names).fillna("Former employee"))
    return frame


def payroll_frame(source=None):
    source = employees if source is None else source
    return pd.DataFrame([{
        "Employee ID": emp.emp_id, "Name": emp.name, "Department": emp.department,
        "Role": emp.role, "Base Salary": emp.base_salary, "Bonus": emp.bonus,
        "Allowances": emp.allowances, "Deductions": emp.deductions,
        "Net Pay": emp.calculate_net_salary(),
    } for emp in source])


# Dashboard
if menu == "Dashboard":
    st.markdown(
        '<section class="dashboard-hero"><div class="eyebrow">ALGATE | PEOPLE OVERVIEW</div>'
        '<h2>Your team at a glance</h2><p>People, attendance, payroll, and progress in one place.</p></section>',
        unsafe_allow_html=True,
    )
    active_count = sum(emp.status == "Active" for emp in employees)
    total_payroll = sum(emp.calculate_net_salary() for emp in employees)
    current_month = date.today().replace(day=1)
    month_records = [item for item in manager.attendance if current_month <= item.work_date <= date.today()]
    attendance_rate = (
        100 * sum(1 if item.status == "Present" else .5 if item.status == "Half Day" else 0 for item in month_records) / len(month_records)
        if month_records else 0
    )
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Team members", len(employees))
    k2.metric("Active", active_count)
    k3.metric("Monthly payroll", f"INR {total_payroll:,.0f}")
    k4.metric("Attendance this month", f"{attendance_rate:.0f}%", help="Based on attendance records entered this month")

    st.subheader("Department snapshot")
    if employees:
        dept_rows = []
        for department in sorted({emp.department for emp in employees}):
            group = [emp for emp in employees if emp.department == department]
            dept_rows.append({
                "Department": department, "Headcount": len(group),
                "Monthly Payroll": sum(emp.calculate_net_salary() for emp in group),
                "Average Net Pay": sum(emp.calculate_net_salary() for emp in group) / len(group),
            })
        st.dataframe(pd.DataFrame(dept_rows), use_container_width=True, hide_index=True)
        csv_download(pd.DataFrame(dept_rows), "Download department report", "department_costs.csv", "dashboard_dept_csv")
    else:
        st.info("Add employees to see department insights.")

    left, right = st.columns(2)
    with left:
        st.subheader("Attendance summary")
        if month_records:
            summary = attendance_frame(month_records)
            st.dataframe(summary, use_container_width=True, hide_index=True)
        else:
            st.info("No attendance has been recorded this month yet.")
    with right:
        st.subheader("Goals in motion")
        completed = sum(task.status == "Completed" for task in manager.tasks)
        completion = (completed / len(manager.tasks) * 100) if manager.tasks else 0
        st.metric("Task completion", f"{completion:.0f}%", f"{completed} of {len(manager.tasks)} completed")
        pending_leave = sum(item.status == "Pending" for item in manager.leave_requests)
        st.metric("Leave requests to review", pending_leave)

    st.subheader("Client pipeline")
    open_clients = [client for client in client_manager.clients if client.status not in {"Enrolled", "Closed"}]
    followups_due = [client for client in open_clients if client.next_follow_up <= date.today()]
    c1, c2, c3 = st.columns(3)
    c1.metric("Client records", len(client_manager.clients))
    c2.metric("Open prospects", len(open_clients))
    c3.metric("Follow-ups due", len(followups_due))
    if client_manager.clients:
        pipeline_frame = pd.DataFrame([
            client.as_dict(employee_names) for client in sorted(
                client_manager.clients, key=lambda item: item.next_follow_up
            )[:5]
        ])
        st.dataframe(pipeline_frame, use_container_width=True, hide_index=True)
    else:
        st.info("No clients added yet. Use Client Services in the sidebar to create your first record.")

# Employee directory
elif menu == "Employees":
    st.subheader("All employees")
    if all_rows:
        frame = pd.DataFrame(all_rows)
        st.dataframe(frame, use_container_width=True, hide_index=True)
        csv_download(frame, "Download employee list", "employees.csv", "employees_csv")
    else:
        st.info("No employees available.")

# Multi-filter employee search
elif menu == "Search & Filter":
    st.subheader("Find the right employee")
    st.caption("Search across employee details, narrow by department, role, pay, and joining date, then sort the results.")
    f1, f2 = st.columns([2, 1])
    query = f1.text_input("Search ID, name, or email")
    sort_by = f2.selectbox("Sort results", ["Name", "Employee ID", "Department", "Net Salary", "Joining Date"])
    departments = sorted({emp.department for emp in employees})
    roles = sorted({emp.role for emp in employees})
    statuses = ["Active", "On Notice", "Inactive"]
    f3, f4, f5 = st.columns(3)
    selected_departments = f3.multiselect("Departments", departments, default=departments)
    selected_roles = f4.multiselect("Roles", roles, default=roles)
    selected_statuses = f5.multiselect("Status", statuses, default=statuses)
    max_salary = max([emp.calculate_net_salary() for emp in employees] or [100000])
    low, high = st.slider("Net salary range", 0.0, float(max(100000, max_salary)), (0.0, float(max(100000, max_salary))), step=1000.0)
    date_col1, date_col2 = st.columns(2)
    join_from = date_col1.date_input("Joined from", value=date(2000, 1, 1))
    join_to = date_col2.date_input("Joined through", value=date.today())
    filtered = [emp for emp in employees
                if emp.department in selected_departments and emp.role in selected_roles
                and emp.status in selected_statuses and low <= emp.calculate_net_salary() <= high
                and join_from <= emp.joining_date <= join_to
                and (query.casefold() in str(emp.emp_id).casefold()
                     or query.casefold() in emp.name.casefold()
                     or query.casefold() in emp.email.casefold())]
    filtered.sort(key=lambda emp: getattr(emp, {"Net Salary": "calculate_net_salary"}.get(sort_by, sort_by.lower().replace(" ", "_")))() if sort_by == "Net Salary" else getattr(emp, {"Employee ID": "emp_id", "Joining Date": "joining_date"}.get(sort_by, sort_by.lower()), ""), reverse=sort_by == "Net Salary")
    result_frame = pd.DataFrame([emp.display_details() for emp in filtered])
    st.caption(f"{len(filtered)} employee(s) match these filters.")
    if not result_frame.empty:
        st.dataframe(result_frame, use_container_width=True, hide_index=True)
        csv_download(result_frame, "Download filtered results", "filtered_employees.csv", "filtered_employees_csv")
    else:
        st.info("No employees match the selected filters.")

# Add employee
elif menu == "Add Employee":
    st.subheader("Add a team member")
    with st.form("add_employee_form"):
        c1, c2 = st.columns(2)
        emp_id = c1.number_input("Employee ID", min_value=1, step=1)
        name = c2.text_input("Full name")
        email = c1.text_input("Email")
        role = c2.selectbox("Role", ["General Employee", "Counsellor", "Trainer", "Manager", "Intern", "Contractor"])
        department = c1.selectbox("Department", ["Administration", "Counselling", "Training", "Admissions", "Operations", "Other"])
        employment_type = c2.selectbox("Employment type", ["Full-time", "Intern", "Contractor"])
        status = c1.selectbox("Status", ["Active", "On Notice", "Inactive"])
        joining_date = c2.date_input("Joining date", value=date.today())
        st.markdown("**Compensation breakdown**")
        p1, p2, p3, p4 = st.columns(4)
        base_salary = p1.number_input("Base salary", min_value=1.0, step=1000.0)
        bonus = p2.number_input("Bonus", min_value=0.0, step=500.0)
        allowances = p3.number_input("Allowances", min_value=0.0, step=500.0)
        deductions = p4.number_input("Deductions", min_value=0.0, step=500.0)
        specialization = st.text_input("Specialization / subject (optional)")
        submitted = st.form_submit_button("Add employee")
    if submitted:
        if not name.strip() or not email.strip():
            st.error("Enter both a name and email address.")
        elif "@" not in email:
            st.error("Enter a valid email address.")
        else:
            if role in {"Intern", "Contractor"}:
                employment_type = role
            kwargs = {"status": status, "joining_date": joining_date, "bonus": bonus,
                      "allowances": allowances, "deductions": deductions,
                      "employment_type": employment_type}
            if role == "Counsellor":
                new_employee = Counsellor(int(emp_id), name, email, base_salary, specialization, **kwargs)
            elif role == "Trainer":
                new_employee = Trainer(int(emp_id), name, email, base_salary, specialization, **kwargs)
            else:
                new_employee = Employee(int(emp_id), name, email, department, base_salary, role=role, **kwargs)
            try:
                manager.add_employee(new_employee)
                st.success("Employee added successfully.")
            except ValueError as error:
                st.error(str(error))

# Update employee
elif menu == "Update Employee":
    st.subheader("Update employee details")
    if not employee_labels:
        st.info("Add an employee first.")
    else:
        selected_label = st.selectbox("Choose an employee", list(employee_labels))
        current = manager.search_employee(employee_labels[selected_label])
        with st.form("update_employee_form"):
            c1, c2 = st.columns(2)
            name = c1.text_input("Full name", value=current.name)
            email = c2.text_input("Email", value=current.email)
            role_options = ["General Employee", "Counsellor", "Trainer", "Manager", "Intern", "Contractor"]
            role = c1.selectbox("Role", role_options, index=role_options.index(current.role) if current.role in role_options else 0)
            department_options = sorted(set(["Administration", "Counselling", "Training", "Admissions", "Operations", current.department, "Other"]))
            department = c2.selectbox("Department", department_options, index=department_options.index(current.department))
            type_options = ["Full-time", "Intern", "Contractor"]
            employment_type = c1.selectbox("Employment type", type_options, index=type_options.index(current.employment_type) if current.employment_type in type_options else 0)
            status_options = ["Active", "On Notice", "Inactive"]
            status = c2.selectbox("Status", status_options, index=status_options.index(current.status) if current.status in status_options else 0)
            joining_date = c1.date_input("Joining date", value=current.joining_date)
            st.markdown("**Compensation breakdown**")
            p1, p2, p3, p4 = st.columns(4)
            base_salary = p1.number_input("Base salary", min_value=1.0, value=float(current.base_salary), step=1000.0)
            bonus = p2.number_input("Bonus", min_value=0.0, value=float(current.bonus), step=500.0)
            allowances = p3.number_input("Allowances", min_value=0.0, value=float(current.allowances), step=500.0)
            deductions = p4.number_input("Deductions", min_value=0.0, value=float(current.deductions), step=500.0)
            saved = st.form_submit_button("Save changes")
        if saved:
            if not name.strip() or not email.strip():
                st.error("Name and email cannot be empty.")
            else:
                manager.update_employee(current.emp_id, name=name.strip(), email=email.strip(), role=role,
                                        department=department, employment_type=employment_type, status=status,
                                        joining_date=joining_date, base_salary=base_salary, bonus=bonus,
                                        allowances=allowances, deductions=deductions)
                st.success("Employee details updated.")

# Client directory
elif menu == "Client Directory":
    st.subheader("Client directory")
    st.caption("Keep track of prospective and current students, their program interests, and follow-ups.")
    st.info("Store only contact details needed for follow-up. Avoid adding payment details or sensitive identity information.")
    q1, q2 = st.columns([2, 1])
    client_query = q1.text_input("Search by client name, email, phone, or program")
    client_statuses = sorted({client.status for client in client_manager.clients})
    selected_client_statuses = q2.multiselect("Status", client_statuses, default=client_statuses)
    client_rows = [client.as_dict(employee_names) for client in client_manager.clients
                   if client.status in selected_client_statuses and
                   client_query.casefold() in " ".join([
                       client.name, client.email, client.phone, client.program
                   ]).casefold()]
    client_rows.sort(key=lambda row: row["Name"].casefold())
    if client_rows:
        client_frame = pd.DataFrame(client_rows)
        st.dataframe(client_frame, use_container_width=True, hide_index=True)
        csv_download(client_frame, "Download client list", "clients.csv", "clients_csv")
        due_clients = [client for client in client_manager.clients
                       if client.next_follow_up <= date.today() and client.status not in {"Enrolled", "Closed"}]
        if due_clients:
            st.markdown("#### Follow-ups due")
            st.write(", ".join(f"{client.name} ({client.next_follow_up})" for client in due_clients))
    else:
        st.info("No client records match. Add a client to start your directory.")

# Add client
elif menu == "Add Client":
    st.subheader("Add a client")
    st.caption("Record the contact method and program they are interested in, then plan a follow-up.")
    with st.form("add_client_form"):
        c1, c2 = st.columns(2)
        name = c1.text_input("Client name")
        email = c2.text_input("Email address (optional)")
        phone = c1.text_input("Phone number (optional)")
        program = c2.selectbox("Program interest", ["Study Abroad", "English Training", "IELTS Preparation", "Other"])
        assigned_options = {"Unassigned": None}
        assigned_options.update({f"{emp.emp_id} — {emp.name}": emp.emp_id for emp in employees if emp.status == "Active"})
        assigned_label = c1.selectbox("Assigned staff member", list(assigned_options))
        status = c2.selectbox("Client status", ["New Lead", "Contacted", "Consultation Booked", "Enrolled", "Closed"])
        follow_up = c1.date_input("Next follow-up", value=date.today())
        notes = st.text_area("Notes", placeholder="Program questions or agreed next steps")
        submitted_client = st.form_submit_button("Save client")
    if submitted_client:
        try:
            client = client_manager.add_client(name, email, phone, program,
                                               assigned_options[assigned_label], status,
                                               follow_up, notes)
            manager.log(f"Added client #{client.client_id} — {client.name}")
            st.success(f"Client {client.name} saved with ID {client.client_id}.")
        except ValueError as error:
            st.error(str(error))

# Update client
elif menu == "Update Client":
    st.subheader("Update client information")
    if not client_labels:
        st.info("Add a client first.")
    else:
        selected_client_label = st.selectbox("Choose a client", list(client_labels))
        current_client = client_manager.get_client(client_labels[selected_client_label])
        with st.form("update_client_form"):
            c1, c2 = st.columns(2)
            client_name = c1.text_input("Client name", value=current_client.name)
            client_email = c2.text_input("Email address", value=current_client.email)
            client_phone = c1.text_input("Phone number", value=current_client.phone)
            program_options = ["Study Abroad", "English Training", "IELTS Preparation", "Other"]
            client_program = c2.selectbox("Program interest", program_options,
                index=program_options.index(current_client.program) if current_client.program in program_options else 3)
            assigned_options = {"Unassigned": None}
            assigned_options.update({f"{emp.emp_id} — {emp.name}": emp.emp_id for emp in employees if emp.status == "Active"})
            assigned_labels = list(assigned_options)
            current_assignee_label = next((label for label, emp_id in assigned_options.items()
                                           if emp_id == current_client.assigned_to), "Unassigned")
            if current_assignee_label == "Unassigned" and current_client.assigned_to is not None:
                current_assignee_label = f"{current_client.assigned_to} — Inactive staff"
                assigned_options[current_assignee_label] = current_client.assigned_to
                assigned_labels = list(assigned_options)
            client_assignee = c1.selectbox("Assigned staff member", assigned_labels,
                index=assigned_labels.index(current_assignee_label))
            status_options = ["New Lead", "Contacted", "Consultation Booked", "Enrolled", "Closed"]
            client_status = c2.selectbox("Client status", status_options,
                index=status_options.index(current_client.status) if current_client.status in status_options else 0)
            client_follow_up = c1.date_input("Next follow-up", value=current_client.next_follow_up)
            client_notes = st.text_area("Notes", value=current_client.notes)
            saved_client = st.form_submit_button("Save client changes")
        if saved_client:
            try:
                client_manager.update_client(
                    current_client.client_id, name=client_name, email=client_email,
                    phone=client_phone, program=client_program,
                    assigned_to=assigned_options[client_assignee], status=client_status,
                    next_follow_up=client_follow_up, notes=client_notes,
                )
                manager.log(f"Updated client #{current_client.client_id} — {client_name.strip()}")
                st.success("Client details updated.")
            except ValueError as error:
                st.error(str(error))

# Attendance
elif menu == "Attendance":
    st.subheader("Attendance & working hours")
    if not employee_labels:
        st.info("Add employees before recording attendance.")
    else:
        selected = st.selectbox("Employee", list(employee_labels), key="attendance_employee")
        emp_id = employee_labels[selected]
        today_record = manager.attendance_for(emp_id)
        a1, a2 = st.columns(2)
        if a1.button("Check in", disabled=bool(today_record), key="check_in"):
            try:
                manager.check_in(emp_id)
                st.success("Check-in recorded.")
            except ValueError as error:
                st.error(str(error))
        can_check_out = bool(today_record and today_record.check_in and not today_record.check_out)
        if a2.button("Check out", disabled=not can_check_out, key="check_out"):
            try:
                record = manager.check_out(emp_id)
                st.success(f"Check-out recorded. Hours worked: {record.hours_worked:.2f}.")
            except ValueError as error:
                st.error(str(error))
        with st.expander("Manager: mark or correct a daily status"):
            with st.form("manual_attendance"):
                m1, m2, m3 = st.columns(3)
                manual_employee = m1.selectbox("Employee", list(employee_labels), key="manual_attendance_employee")
                manual_date = m2.date_input("Work date", value=date.today())
                manual_status = m3.selectbox("Status", ["Present", "Absent", "Half Day"])
                manual_saved = st.form_submit_button("Save attendance status")
            if manual_saved:
                manager.mark_attendance(employee_labels[manual_employee], manual_date, manual_status)
                st.success("Attendance status saved.")

    st.markdown("#### Monthly summary")
    month_start = date.today().replace(day=1)
    month_records = [item for item in manager.attendance if month_start <= item.work_date <= date.today()]
    summary_rows = []
    for emp in employees:
        records = [item for item in month_records if item.emp_id == emp.emp_id]
        credited = sum(1 if item.status == "Present" else .5 if item.status == "Half Day" else 0 for item in records)
        summary_rows.append({"Employee": emp.name, "Department": emp.department,
                             "Days recorded": len(records), "Present days": credited,
                             "Attendance %": round(100 * credited / len(records), 1) if records else 0})
    summary_frame = pd.DataFrame(summary_rows)
    st.dataframe(summary_frame, use_container_width=True, hide_index=True)
    csv_download(attendance_frame(), "Download attendance log", "attendance.csv", "attendance_csv")
    if not summary_frame.empty:
        csv_download(summary_frame, "Download monthly summary", "attendance_summary.csv", "attendance_summary_csv")

# Leave
elif menu == "Leave Management":
    st.subheader("Leave requests & balances")
    if employee_labels:
        with st.expander("Create a leave request", expanded=True):
            with st.form("leave_request_form"):
                c1, c2 = st.columns(2)
                leave_employee = c1.selectbox("Employee", list(employee_labels))
                leave_type = c2.selectbox("Leave type", ["Casual", "Sick", "Earned"])
                start_date = c1.date_input("Start date", value=date.today())
                end_date = c2.date_input("End date", value=date.today())
                leave_days = c1.number_input("Leave days", min_value=1, step=1)
                reason = c2.text_input("Reason")
                requested = st.form_submit_button("Submit request")
            if requested:
                emp_id = employee_labels[leave_employee]
                if end_date < start_date:
                    st.error("End date must be on or after the start date.")
                else:
                    try:
                        manager.request_leave(emp_id, leave_type, start_date, end_date, int(leave_days), reason)
                        st.success("Leave request submitted for review.")
                    except ValueError as error:
                        st.error(str(error))
        st.markdown("#### Current leave balances")
        balance_rows = [{"Employee": emp.name, "Casual": emp.leave_balances.get("Casual", 0),
                         "Sick": emp.leave_balances.get("Sick", 0), "Earned": emp.leave_balances.get("Earned", 0)} for emp in employees]
        st.dataframe(pd.DataFrame(balance_rows), use_container_width=True, hide_index=True)
    if manager.leave_requests:
        st.markdown("#### Requests")
        leave_rows = [req.as_dict(employee_names.get(req.emp_id, "Former employee")) for req in manager.leave_requests]
        st.dataframe(pd.DataFrame(leave_rows), use_container_width=True, hide_index=True)
        for req in manager.leave_requests:
            if req.status == "Pending":
                st.write(f"**{employee_names.get(req.emp_id, 'Former employee')}** · {req.leave_type}, {req.days} day(s), {req.start_date} to {req.end_date}")
                approve_col, reject_col = st.columns(2)
                try:
                    if approve_col.button("Approve", key=f"approve_leave_{req.request_id}"):
                        manager.review_leave(req.request_id, "Approved")
                        st.success("Leave approved and balance updated.")
                    if reject_col.button("Reject", key=f"reject_leave_{req.request_id}"):
                        manager.review_leave(req.request_id, "Rejected")
                        st.info("Leave request rejected.")
                except ValueError as error:
                    st.error(str(error))
    else:
        st.info("There are no leave requests yet.")

# Payroll
elif menu == "Payroll":
    st.subheader("Payroll & compensation")
    st.caption("Net pay = base salary + bonus + allowances − deductions.")
    frame = payroll_frame()
    if not frame.empty:
        total_base = frame["Base Salary"].sum()
        total_net = frame["Net Pay"].sum()
        c1, c2, c3 = st.columns(3)
        c1.metric("Base payroll", f"INR {total_base:,.0f}")
        c2.metric("Net payroll", f"INR {total_net:,.0f}")
        c3.metric("Team members", len(frame))
        st.dataframe(frame, use_container_width=True, hide_index=True)
        csv_download(frame, "Download payroll CSV", "payroll.csv", "payroll_csv")
        payroll_by_department = frame.groupby("Department", as_index=False).agg(
            Headcount=("Employee ID", "count"), TotalPayroll=("Net Pay", "sum"), AverageNetPay=("Net Pay", "mean"))
        st.markdown("#### Department cost comparison")
        st.dataframe(payroll_by_department, use_container_width=True, hide_index=True)
        csv_download(payroll_by_department, "Download department payroll", "department_payroll.csv", "dept_payroll_csv")
    else:
        st.info("Add employees to create payroll reports.")

# Tasks and goals
elif menu == "Tasks & Goals":
    st.subheader("Tasks & goals")
    if employee_labels:
        with st.expander("Assign a task", expanded=not manager.tasks):
            with st.form("assign_task_form"):
                c1, c2 = st.columns(2)
                task_employee = c1.selectbox("Assign to", list(employee_labels))
                task_title = c2.text_input("Task or goal")
                deadline = c1.date_input("Deadline", value=date.today())
                assigned = st.form_submit_button("Assign task")
            if assigned:
                if task_title.strip():
                    manager.assign_task(employee_labels[task_employee], task_title.strip(), deadline)
                    st.success("Task assigned.")
                else:
                    st.error("Enter a task name.")
    if manager.tasks:
        done_count = sum(task.status == "Completed" for task in manager.tasks)
        st.metric("Completion rate", f"{100 * done_count / len(manager.tasks):.0f}%", f"{done_count} of {len(manager.tasks)} completed")
        st.markdown("#### Update task progress")
        for task in manager.tasks:
            row1, row2, row3 = st.columns([3, 2, 1])
            row1.write(f"**{task.title}** · {employee_names.get(task.emp_id, 'Former employee')} · due {task.deadline}")
            task_status = row2.selectbox("Status", ["Pending", "In Progress", "Completed"], index=["Pending", "In Progress", "Completed"].index(task.status), key=f"task_status_{task.task_id}", label_visibility="collapsed")
            if row3.button("Save", key=f"save_task_{task.task_id}") and task_status != task.status:
                manager.set_task_status(task.task_id, task_status)
                st.success("Task status updated.")
        tasks_frame = pd.DataFrame([task.as_dict(employee_names.get(task.emp_id, "Former employee")) for task in manager.tasks])
        csv_download(tasks_frame, "Download task list", "tasks.csv", "tasks_csv")
    else:
        st.info("No tasks assigned yet.")

# Activity log
elif menu == "Activity Log":
    st.subheader("Activity log")
    st.caption("Recent changes made during this app session.")
    if manager.activity_log:
        log_frame = pd.DataFrame(manager.activity_log)
        st.dataframe(log_frame, use_container_width=True, hide_index=True)
        csv_download(log_frame, "Download activity log", "activity_log.csv", "activity_log_csv")
    else:
        st.info("Actions will appear here as employees, attendance, leave, and tasks are updated.")

# Delete employee
elif menu == "Delete Employee":
    st.subheader("Delete employee")
    if not employee_labels:
        st.info("There are no employees to delete.")
    else:
        delete_label = st.selectbox("Choose employee", list(employee_labels))
        st.warning("Deleting an employee removes them from the current in-memory employee list.")
        if st.button("Delete employee", type="primary"):
            manager.delete_employee(employee_labels[delete_label])
            st.success("Employee deleted.")
