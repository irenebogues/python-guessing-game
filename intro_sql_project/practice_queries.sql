-- Query: See every customer
SELECT *
FROM customers;

-- Query: See active projects only
SELECT project_name, project_type, status, budget
FROM projects
WHERE status != 'Complete';

-- Query: Sort projects from highest budget to lowest
SELECT project_name, budget
FROM projects
ORDER BY budget DESC;

-- Query: Join customers to their projects
SELECT customers.name, projects.project_name, projects.status
FROM customers
JOIN projects
    ON customers.customer_id = projects.customer_id;

-- Query: Count projects for each customer
SELECT customers.name, COUNT(projects.project_id) AS project_count
FROM customers
JOIN projects
    ON customers.customer_id = projects.customer_id
GROUP BY customers.name;

-- Query: Add up budget by project status
SELECT status, SUM(budget) AS total_budget
FROM projects
GROUP BY status;

-- Query: Show unfinished tasks with project names
SELECT projects.project_name, tasks.task_name, tasks.owner, tasks.due_date
FROM tasks
JOIN projects
    ON tasks.project_id = projects.project_id
WHERE tasks.is_done = 0
ORDER BY tasks.due_date;

-- Query: Count unfinished tasks for each project
SELECT projects.project_name, COUNT(tasks.task_id) AS unfinished_tasks
FROM projects
JOIN tasks
    ON projects.project_id = tasks.project_id
WHERE tasks.is_done = 0
GROUP BY projects.project_name
ORDER BY unfinished_tasks DESC;
