from datetime import date, datetime


class Employee:
    def __init__(
        self, emp_id, name, email, department, salary, role="General Employee",
        status="Active", joining_date=None, bonus=0, allowances=0, deductions=0,
        employment_type="Full-time",
    ):
        self.emp_id = int(emp_id)
        self.name = name.strip()
        self.email = email.strip()
        self.department = department
        self.role = role
        self.status = status
        self.employment_type = employment_type
        self.joining_date = joining_date or date.today()
        self.base_salary = float(salary)
        self.bonus = float(bonus)
        self.allowances = float(allowances)
        self.deductions = float(deductions)
        self.leave_balances = self.default_leave_balances(employment_type)

    @staticmethod
    def default_leave_balances(employment_type):
        if employment_type == "Intern":
            return {"Casual": 3, "Sick": 3, "Earned": 0}
        if employment_type == "Contractor":
            return {"Casual": 0, "Sick": 0, "Earned": 0}
        return {"Casual": 7, "Sick": 7, "Earned": 12}

    def calculate_net_salary(self):
        return self.base_salary + self.bonus + self.allowances - self.deductions

    def get_salary(self):
        return self.calculate_net_salary()

    def update_salary(self, new_salary):
        if new_salary <= 0:
            raise ValueError("Base salary must be greater than zero")
        self.base_salary = float(new_salary)

    def display_details(self):
        return {
            "Employee ID": self.emp_id,
            "Name": self.name,
            "Email": self.email,
            "Department": self.department,
            "Role": self.role,
            "Employment Type": self.employment_type,
            "Status": self.status,
            "Joining Date": self.joining_date,
            "Base Salary": self.base_salary,
            "Bonus": self.bonus,
            "Allowances": self.allowances,
            "Deductions": self.deductions,
            "Net Salary": self.calculate_net_salary(),
        }


class Counsellor(Employee):
    def __init__(self, emp_id, name, email, salary, specialization, **kwargs):
        super().__init__(emp_id, name, email, "Counselling", salary,
                         role="Counsellor", **kwargs)
        self.specialization = specialization

    def display_details(self):
        details = super().display_details()
        details["Specialization"] = self.specialization
        return details


class Trainer(Employee):
    def __init__(self, emp_id, name, email, salary, subject, **kwargs):
        super().__init__(emp_id, name, email, "Training", salary,
                         role="Trainer", **kwargs)
        self.subject = subject

    def display_details(self):
        details = super().display_details()
        details["Subject"] = self.subject
        return details


class AttendanceRecord:
    def __init__(self, emp_id, work_date=None):
        self.emp_id = int(emp_id)
        self.work_date = work_date or date.today()
        self.check_in = None
        self.check_out = None
        self.status = "Absent"

    @property
    def hours_worked(self):
        if not self.check_in or not self.check_out:
            return 0.0
        return round((self.check_out - self.check_in).total_seconds() / 3600, 2)

    @property
    def late(self):
        return bool(self.check_in and self.check_in.time() > datetime.strptime("09:15", "%H:%M").time())

    def as_dict(self):
        return {
            "Employee ID": self.emp_id,
            "Date": self.work_date,
            "Check In": self.check_in.strftime("%H:%M") if self.check_in else "",
            "Check Out": self.check_out.strftime("%H:%M") if self.check_out else "",
            "Hours": self.hours_worked,
            "Status": self.status,
            "Late": "Yes" if self.late else "No",
        }


class LeaveRequest:
    def __init__(self, request_id, emp_id, leave_type, start_date, end_date, days, reason=""):
        self.request_id = request_id
        self.emp_id = int(emp_id)
        self.leave_type = leave_type
        self.start_date = start_date
        self.end_date = end_date
        self.days = int(days)
        self.reason = reason
        self.status = "Pending"
        self.reviewed_at = None

    def as_dict(self, employee_name=""):
        return {
            "Request": self.request_id, "Employee ID": self.emp_id,
            "Employee": employee_name, "Type": self.leave_type,
            "Start": self.start_date, "End": self.end_date,
            "Days": self.days, "Reason": self.reason, "Status": self.status,
        }


class Task:
    def __init__(self, task_id, emp_id, title, deadline, status="Pending"):
        self.task_id = task_id
        self.emp_id = int(emp_id)
        self.title = title
        self.deadline = deadline
        self.status = status
        self.created_at = datetime.now()

    def as_dict(self, employee_name=""):
        return {
            "Task ID": self.task_id, "Employee ID": self.emp_id,
            "Employee": employee_name, "Task": self.title,
            "Deadline": self.deadline, "Status": self.status,
        }


class EmployeeManager:
    def __init__(self):
        self.employees = [
            Counsellor(101, "Arun", "arun@example.com", 25000, "Study Abroad"),
            Counsellor(102, "Anjali", "anjali@example.com", 28000, "UK Admissions"),
            Trainer(103, "Rahul", "rahul@example.com", 22000, "English"),
            Trainer(104, "Meera", "meera@example.com", 24000, "IELTS"),
            Employee(105, "Vishnu", "vishnu@example.com", "Administration", 30000),
        ]
        self.attendance = []
        self.leave_requests = []
        self.tasks = []
        self.activity_log = []
        self._next_leave_id = 1
        self._next_task_id = 1

    def ensure_schema(self):
        # Fill in new fields if a Streamlit session still holds an older manager.
        for emp in self.employees:
            if not hasattr(emp, "base_salary"):
                emp.base_salary = float(getattr(emp, "_Employee__salary", 0))
            inferred_role = (
                "Counsellor" if isinstance(emp, Counsellor)
                else "Trainer" if isinstance(emp, Trainer)
                else "General Employee"
            )
            for name, value in {
                "bonus": 0.0, "allowances": 0.0, "deductions": 0.0,
                "role": inferred_role, "status": "Active",
                "employment_type": "Full-time",
                "joining_date": date.today(),
                "leave_balances": {"Casual": 7, "Sick": 7, "Earned": 12},
            }.items():
                if not hasattr(emp, name):
                    setattr(emp, name, value.copy() if isinstance(value, dict) else value)
        for name, value in {
            "attendance": [], "leave_requests": [], "tasks": [],
            "activity_log": [], "_next_leave_id": 1, "_next_task_id": 1,
        }.items():
            if not hasattr(self, name):
                setattr(self, name, value)

    def log(self, action):
        self.activity_log.insert(0, {"Time": datetime.now(), "Action": action})

    def add_employee(self, employee):
        if self.search_employee(employee.emp_id):
            raise ValueError("Employee ID already exists")
        self.employees.append(employee)
        self.log(f"Added employee #{employee.emp_id} — {employee.name}")

    def update_employee(self, emp_id, **fields):
        employee = self.search_employee(emp_id)
        if not employee:
            raise ValueError("Employee not found")
        previous_employment_type = employee.employment_type
        for field, value in fields.items():
            if field == "base_salary":
                employee.update_salary(value)
            elif field in {"name", "email", "department", "role", "status", "joining_date", "bonus", "allowances", "deductions", "employment_type"}:
                setattr(employee, field, value)
        if employee.employment_type != previous_employment_type:
            balances = Employee.default_leave_balances(employee.employment_type)
            for request in self.leave_requests:
                if request.emp_id == employee.emp_id and request.status == "Approved":
                    balances[request.leave_type] = max(0, balances[request.leave_type] - request.days)
            employee.leave_balances = balances
        self.log(f"Updated employee #{employee.emp_id} — {employee.name}")
        return employee

    def search_employee(self, emp_id):
        for employee in self.employees:
            if employee.emp_id == int(emp_id):
                return employee
        return None

    def delete_employee(self, emp_id):
        employee = self.search_employee(emp_id)
        if employee:
            self.employees.remove(employee)
            self.log(f"Deleted employee #{employee.emp_id} — {employee.name}")
            return True
        return False

    def get_all_employees(self):
        return self.employees

    def attendance_for(self, emp_id, work_date=None):
        work_date = work_date or date.today()
        return next((record for record in self.attendance
                     if record.emp_id == int(emp_id) and record.work_date == work_date), None)

    def check_in(self, emp_id):
        if self.attendance_for(emp_id):
            raise ValueError("An attendance record already exists for this employee today")
        record = AttendanceRecord(emp_id)
        record.check_in = datetime.now()
        record.status = "Present"
        self.attendance.append(record)
        self.log(f"Checked in employee #{int(emp_id)}")
        return record

    def check_out(self, emp_id):
        record = self.attendance_for(emp_id)
        if not record or not record.check_in:
            raise ValueError("Check-in must be recorded first")
        if record.check_out:
            raise ValueError("This employee has already checked out today")
        record.check_out = datetime.now()
        if record.hours_worked < 4:
            record.status = "Half Day"
        else:
            record.status = "Present"
        self.log(f"Checked out employee #{int(emp_id)} ({record.hours_worked} hours)")
        return record

    def mark_attendance(self, emp_id, work_date, status):
        record = self.attendance_for(emp_id, work_date)
        if not record:
            record = AttendanceRecord(emp_id, work_date)
            self.attendance.append(record)
        record.status = status
        self.log(f"Marked {status.lower()} for employee #{int(emp_id)} on {work_date}")
        return record

    def request_leave(self, emp_id, leave_type, start_date, end_date, days, reason=""):
        employee = self.search_employee(emp_id)
        if not employee:
            raise ValueError("Employee not found")
        if days < 1 or days > employee.leave_balances.get(leave_type, 0):
            raise ValueError(f"Insufficient {leave_type.lower()} leave balance")
        request = LeaveRequest(self._next_leave_id, emp_id, leave_type, start_date, end_date, days, reason)
        self._next_leave_id += 1
        self.leave_requests.append(request)
        self.log(f"Leave requested by employee #{int(emp_id)} ({leave_type}, {days} days)")
        return request

    def review_leave(self, request_id, decision):
        request = next((item for item in self.leave_requests if item.request_id == request_id), None)
        if not request or request.status != "Pending":
            raise ValueError("Pending leave request not found")
        if decision == "Approved":
            employee = self.search_employee(request.emp_id)
            if employee.leave_balances.get(request.leave_type, 0) < request.days:
                raise ValueError("The employee no longer has enough leave balance")
            employee.leave_balances[request.leave_type] -= request.days
        request.status = decision
        request.reviewed_at = datetime.now()
        self.log(f"{decision} leave request #{request.request_id} for employee #{request.emp_id}")

    def assign_task(self, emp_id, title, deadline):
        task = Task(self._next_task_id, emp_id, title, deadline)
        self._next_task_id += 1
        self.tasks.append(task)
        self.log(f"Assigned task #{task.task_id} to employee #{int(emp_id)}")
        return task

    def set_task_status(self, task_id, status):
        task = next((item for item in self.tasks if item.task_id == task_id), None)
        if not task:
            raise ValueError("Task not found")
        task.status = status
        self.log(f"Changed task #{task.task_id} status to {status}")
