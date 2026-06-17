INSERT INTO customers (customer_id, name, city, email)
VALUES
    (1, 'Chelsea Piers', 'New York', 'team@chelseapiers.example'),
    (2, 'North Star Cafe', 'Brooklyn', 'hello@northstar.example'),
    (3, 'Bright Path Coaching', 'Queens', 'contact@brightpath.example'),
    (4, 'Green Garden Studio', 'Jersey City', 'info@greengarden.example');

INSERT INTO projects (
    project_id,
    customer_id,
    project_name,
    project_type,
    status,
    budget,
    start_date,
    due_date
)
VALUES
    (1, 1, 'Executive Dashboard', 'Dashboard', 'In Progress', 2500, '2026-06-01', '2026-07-15'),
    (2, 2, 'Cafe Website Refresh', 'Website', 'Planning', 1800, '2026-06-10', '2026-08-01'),
    (3, 3, 'Client Intake Tracker', 'Automation', 'In Progress', 1200, '2026-05-20', '2026-06-30'),
    (4, 4, 'Booking Form Cleanup', 'Website', 'Complete', 900, '2026-04-15', '2026-05-10'),
    (5, 1, 'Meeting Notes Organizer', 'AI Agent', 'Planning', 1500, '2026-06-18', '2026-07-20');

INSERT INTO tasks (task_id, project_id, task_name, owner, is_done, due_date)
VALUES
    (1, 1, 'List dashboard questions', 'Irene', 1, '2026-06-05'),
    (2, 1, 'Choose key metrics', 'Irene', 0, '2026-06-20'),
    (3, 2, 'Collect website photos', 'Client', 0, '2026-06-22'),
    (4, 2, 'Draft homepage sections', 'Irene', 0, '2026-06-28'),
    (5, 3, 'Create intake fields', 'Irene', 1, '2026-05-25'),
    (6, 3, 'Test form responses', 'Irene', 0, '2026-06-25'),
    (7, 4, 'Publish updated form', 'Irene', 1, '2026-05-09'),
    (8, 5, 'Write agent instructions', 'Irene', 0, '2026-06-30');
