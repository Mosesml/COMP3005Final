# COMP3005Final

reqs 

2.1 Member Functions
Members interact with the system to manage personal data, monitor progress, and schedule
services. At least 4 operations must be implemented.
● User Registration: Create a new member with unique email and basic profile info. -
● Profile Management: Update personal details, fitness goals (e.g., weight target), and input new health metrics (e.g., weight, heart rate). -
● Health History: Log multiple metric entries; do not overwrite. Must support time-stamped entries. -
● Dashboard: Show latest health stats, active goals, past class count, upcoming sessions. 
● PT Session Scheduling: Book or reschedule training with a trainer, validating availability and room conflicts. 
● Group Class Registration: Register for scheduled classes if capacity permits. -

2.2 Trainer Functions
Trainers manage their working hours and access limited member data. At least 2 operations must
be implemented.
● Set Availability: Define time windows when available for sessions or classes. Prevent overlap. 
● Schedule View: See assigned PT sessions and classes. -
● Member Lookup: Search by name (case-insensitive) and view current goal and last metric. No editing rights. -

2.3 Administrative Staff Functions
Admins coordinate resources and simulate payments. At least 2 operations must be implemented.
● Room Booking: Assign rooms for sessions or classes. Prevent double-booking. -
● Equipment Maintenance: Log issues, track repair status, associate with room/equipment.
● Class Management: Define new classes, assign trainers/rooms/time, update schedules. -
● Billing & Payment: Generate bills, add line items, record payments. Simulate status updates.

Running:

source .venv/bin/activate
cd fitness-project
python main.py

Sources

Datetime: https://stackoverflow.com/questions/13370317/sqlalchemy-default-datetime?__cf_chl_tk=ClLxGgsPA8q5Z7ukkAG4Z6Qwiv8vBemf4C6Mx1Ibzr7RVKj0UFGko4eX58hBvqJY4ey6YYFEuoJBaLLf-zj9A4Xepmqd-jibEiduRMzbvZxIGK8qMm1QHxltuQgQoe89VX_STy0qqXx4wx4c_zGsvNSW4v71IjnpdyUh

Setup: https://www.learndatasci.com/tutorials/using-databases-python-postgres-sqlalchemy-and-alembic/