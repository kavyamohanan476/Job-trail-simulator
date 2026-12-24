"""Idempotent database seed script for Job Trail Simulator.

Populates only catalog data (jobs and tasks) — never user data.
Safe to run multiple times and automatically invoked on app startup.
"""

from database import SessionLocal, engine
import models

SEED_JOBS = [{'id': 'job_data',
  'title': 'Data Analyst',
  'description': 'Analyze complex data sets to help companies make better business decisions.',
  'category': 'Data',
  'image_url': 'https://images.unsplash.com/photo-1551288049-bbbda5366392?w=800&auto=format&fit=crop',
  'is_upcoming': 1,
  'skills': None},
 {'id': 'job_db',
  'title': 'Database Developer',
  'description': 'Design, develop and maintain database systems for optimal performance.',
  'category': 'Database',
  'image_url': 'https://images.unsplash.com/photo-1544383835-bda2bc66a55d?w=800&auto=format&fit=crop',
  'is_upcoming': 1,
  'skills': None},
 {'id': 'job_dev',
  'title': 'Software Developer',
  'description': 'Develop and maintain software applications using modern programming languages '
                 'and frameworks.',
  'category': 'Development',
  'image_url': 'https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=800&auto=format&fit=crop',
  'is_upcoming': 0,
  'skills': 'JavaScript,React,Node.js,Python,SQL,Git'},
 {'id': 'job_test',
  'title': 'Software Tester',
  'description': 'Ensure software quality by running manual and automated tests.',
  'category': 'QA',
  'image_url': 'https://images.unsplash.com/photo-1509062522246-3755977927d7?w=800&auto=format&fit=crop',
  'is_upcoming': 1,
  'skills': None},
 {'id': 'job_uiux',
  'title': 'UI/UX Designer',
  'description': 'Design intuitive user interfaces and user experiences for web and mobile '
                 'applications.',
  'category': 'Design',
  'image_url': 'https://images.unsplash.com/photo-1550751827-4bd374c3f58b?w=800&auto=format&fit=crop',
  'is_upcoming': 1,
  'skills': None}]

SEED_TASKS = [{'id': 'data_t1',
  'job_id': 'job_data',
  'level': 'Beginner',
  'number': 1,
  'title': 'Data Hygiene & Cleaning',
  'description': 'Cleanse a raw customer dataset. Identify and remove duplicates, and normalize '
                 'the date format to YYYY-MM-DD.',
  'initial_code': 'SELECT * FROM raw_data WHERE date IS NOT NULL;',
  'hint': 'Use DISTINCT and DATE() functions to clean the output.',
  'duration': 20},
 {'id': 't1_data',
  'job_id': 'job_data',
  'level': 'Beginner',
  'number': 1,
  'title': 'Data Cleaning with Python',
  'description': 'Clean a dataset of customer records by removing duplicates and handling missing '
                 'values.',
  'initial_code': 'import pandas as pd\n'
                  '\n'
                  'def clean_data(df):\n'
                  '    # TODO: Remove duplicates and fill missing values\n'
                  '    return df',
  'hint': 'Use pandas methods like drop_duplicates() and fillna().',
  'duration': 30},
 {'id': 'data_t2',
  'job_id': 'job_data',
  'level': 'Intermediate',
  'number': 2,
  'title': 'Sales Trend Visualization',
  'description': 'Generate a Q3 revenue report grouped by region. Identify the top 3 categories '
                 'contributing to growth and visualize the anomalies.',
  'initial_code': 'SELECT region, SUM(revenue) FROM sales GROUP BY region;',
  'hint': "Filter by 'Q3' and sort by revenue in descending order.",
  'duration': 45},
 {'id': 'data_t3',
  'job_id': 'job_data',
  'level': 'Professional',
  'number': 3,
  'title': 'Predictive Growth Synthesis',
  'description': 'Analyze multifaceted data points to project Q4 growth. Synthesize findings into '
                 'a strategic summary for executive stakeholders.',
  'initial_code': '-- SQL Query for synthesis\n'
                  'SELECT project_growth(historical_data) FROM enterprise;',
  'hint': "Look for the 'Electronics' sector deviation in the North region.",
  'duration': 60},
 {'id': 'db_t1',
  'job_id': 'job_db',
  'level': 'Beginner',
  'number': 1,
  'title': 'Relational Schema Design',
  'description': "Design a relational schema for a simple E-commerce store. Define the 'Customers' "
                 "and 'Orders' tables with appropriate primary and foreign keys.",
  'initial_code': 'CREATE TABLE customers (id INT PRIMARY KEY);',
  'hint': "Add an 'order_id' to the orders table that references customers.id.",
  'duration': 25},
 {'id': 't1_db',
  'job_id': 'job_db',
  'level': 'Beginner',
  'number': 1,
  'title': 'Design Customer Schema',
  'description': 'Create a SQL table definition for storing customer information including email '
                 'and phone number.',
  'initial_code': 'CREATE TABLE customers (\n'
                  '    id INT PRIMARY KEY,\n'
                  '    -- TODO: Add remaining fields\n'
                  ');',
  'hint': 'Add VARCHAR columns for name, email, and phone.',
  'duration': 20},
 {'id': 'db_t2',
  'job_id': 'job_db',
  'level': 'Intermediate',
  'number': 2,
  'title': 'Query Optimization',
  'description': 'A slow-running JOIN query is killing production performance. Identify the '
                 'bottleneck and add the necessary indexes to achieve sub-second execution.',
  'initial_code': 'SELECT * FROM orders JOIN shipping ON orders.id = shipping.order_id;',
  'hint': "Check if 'order_id' in the shipping table has an index.",
  'duration': 40},
 {'id': 'db_t3',
  'job_id': 'job_db',
  'level': 'Professional',
  'number': 3,
  'title': 'High Availability Strategy',
  'description': 'Design a failover strategy for a global banking database. Implement a '
                 'Primary-Replica architecture with automatic switchover.',
  'initial_code': "/* Replication Config */\nSET GLOBAL gtid_mode = 'ON';",
  'hint': 'Consider the impact of network latency on synchronous replication.',
  'duration': 50},
 {'id': 't1',
  'job_id': 'job_dev',
  'level': 'Beginner',
  'number': 1,
  'title': 'Fix Broken Function Interface',
  'description': 'The core API function responsible for user status updates is returning a '
                 'malformed response object. Currently, the function returns a statusCode key, but '
                 'the frontend interface expects a key named status.',
  'initial_code': '/**\n'
                  ' * Formats the API response for the frontend dashboard.\n'
                  ' */\n'
                  'export function formatResponse(data, code) {\n'
                  '  return {\n'
                  "    statusCode: code, // BUG: Should be 'status'\n"
                  '    data: data,\n'
                  '    timestamp: Date.now()\n'
                  '  };\n'
                  '}',
  'hint': "Change 'statusCode' to 'status' to match the frontend expectation.",
  'duration': 15},
 {'id': 't2',
  'job_id': 'job_dev',
  'level': 'Beginner',
  'number': 2,
  'title': 'Code Explanation Task',
  'description': 'Analyze the Tic-Tac-Toe winner-checking algorithm and provide a structured '
                 'breakdown of how the logic functions.',
  'initial_code': 'function checkWinner(squares) {\n'
                  '  const lines = [\n'
                  '    [0, 1, 2], [3, 4, 5], [6, 7, 8], // Rows\n'
                  '    [0, 3, 6], [1, 4, 7], [2, 5, 8], // Cols\n'
                  '    [0, 4, 8], [2, 4, 6]             // Diagonals\n'
                  '  ];\n'
                  '\n'
                  '  for (let i = 0; i < lines.length; i++) {\n'
                  '    const [a, b, c] = lines[i];\n'
                  '    if (squares[a] && squares[a] === squares[b] && squares[a] === squares[c]) '
                  '{\n'
                  '      return squares[a];\n'
                  '    }\n'
                  '  }\n'
                  '  return null;\n'
                  '}',
  'hint': 'Focus on how the loop iterates through defined winning combinations (rows, columns, '
          'diagonals) and checks if the corresponding board indices have matching non-null values.',
  'duration': 20},
 {'id': 't3',
  'job_id': 'job_dev',
  'level': 'Beginner',
  'number': 3,
  'title': 'Form Debugging',
  'description': 'Identify and fix the SQL injection vulnerability in the login handler. The query '
                 'uses string formatting which is unsafe.',
  'initial_code': 'from flask import request, jsonify\n'
                  'import sqlite3\n'
                  '\n'
                  "@app.route('/api/login', methods=['POST'])\n"
                  'def login_handler():\n'
                  '    data = request.json\n'
                  "    email = data.get('email')\n"
                  "    pwd = data.get('password')\n"
                  '\n'
                  '    # UNSAFE: String formatting allows SQL injection\n'
                  '    query = f"SELECT * FROM users WHERE email=\'{email}\' AND pass=\'{pwd}\'"\n'
                  '    cursor.execute(query) # CRASH HERE\n'
                  '    user = cursor.fetchone()',
  'hint': "Use parameterized queries (e.g., 'SELECT ... WHERE email=?') to prevent injection.",
  'duration': 25},
 {'id': 't_todo_priority',
  'job_id': 'job_dev',
  'level': 'Intermediate',
  'number': 4,
  'title': 'Priority Tags Feature',
  'description': 'Enhance the To-Do application by adding priority levels (Low, Medium, High). '
                 'Requirements: 1) Implement a priority selector dropdown in TodoList.js. 2) '
                 'Update server.js to store the priority field. 3) Implement automatic sorting by '
                 'priority.',
  'initial_code': '// TodoList.js snippet\n'
                  '// TODO: Implement priority logic here\n'
                  'const addTask = (text, priority) => {\n'
                  '  // your code\n'
                  '};',
  'hint': 'Check TodoList.js for the addTask function and add a <select> for priority.',
  'duration': 45},
 {'id': 't_blog_api',
  'job_id': 'job_dev',
  'level': 'Intermediate',
  'number': 5,
  'title': 'Blog API Implementation',
  'description': 'Implement an endpoint to handle the creation of new blog posts with validation '
                 'and database persistence. Requirement: title length >= 5, authorId must be '
                 'integer, and use PostModel.save().',
  'initial_code': "const { PostModel } = require('../models');\n"
                  '\n'
                  '// BROKEN CODE - NEEDS CORRECTION\n'
                  'exports.createPost = (req, res) => {\n'
                  '    const { title, content } = req; // Should be req.body\n'
                  '\n'
                  '    // TODO: \n'
                  "    // 1. Add 'async' to the function\n"
                  "    // 2. Extract 'authorId' from req.body\n"
                  '    // 3. Add validation (title >= 5 chars, etc.)\n'
                  "    // 4. Use 'await PostModel.save({...})'\n"
                  '    // 5. Return status 201\n'
                  '\n'
                  '    const result = PostModel.save({ title, content });\n'
                  '    res.send(result);\n'
                  '};',
  'hint': 'Ensure you use req.body and handle the async nature of PostModel.save().',
  'duration': 30},
 {'id': 't7_sys_design',
  'job_id': 'job_dev',
  'level': 'Professional',
  'number': 7,
  'title': 'Design a Scalable System',
  'description': 'Architect a distributed system for a real-time messaging platform supporting '
                 '10M+ daily active users. Focus on high availability, low latency, and service '
                 'decoupling.',
  'initial_code': '/* Nodes: API Gateway, Kafka, User Service, User DB */\n'
                  'Explanation: [Your detailed architecture breakdown here]',
  'hint': 'Use the canvas to place Load Balancers and Message Queues to handle high-load '
          'scenarios.',
  'duration': 60},
 {'id': 'qa_t1',
  'job_id': 'job_test',
  'level': 'Beginner',
  'number': 1,
  'title': 'UI Regression Bug Hunt',
  'description': 'Identify 3 UI bugs in the staging environment dashboard. Focus on visual '
                 'overflows and dead links.',
  'initial_code': '/* Log your findings here */',
  'hint': "Notice the 'Instance Revenue' card overflow.",
  'duration': 20},
 {'id': 't1_test',
  'job_id': 'job_test',
  'level': 'Beginner',
  'number': 1,
  'title': 'Write a Test Case',
  'description': 'Write a unit test for a function that calculates the sum of an array.',
  'initial_code': "describe('sum', () => {\n"
                  "  it('should return 0 for empty array', () => {\n"
                  '    // TODO: Write expectation\n'
                  '  });\n'
                  '});',
  'hint': 'Use expect(sum([])).toBe(0);',
  'duration': 15},
 {'id': 'qa_t2',
  'job_id': 'job_test',
  'level': 'Intermediate',
  'number': 2,
  'title': 'API Automation Suite',
  'description': "Write a regression test suite for the 'Auth_Endpoint'. Ensure it handles "
                 'malformed JWT tokens and expired sessions correctly.',
  'initial_code': "test('auth', () => {\n  // TODO: Add JWT validation test\n});",
  'hint': 'Use a mock expired token to verify the 401 Unauthorized response.',
  'duration': 45},
 {'id': 'qa_t3',
  'job_id': 'job_test',
  'level': 'Professional',
  'number': 3,
  'title': 'Security Vulnerability Audit',
  'description': "Perform a deep-dive security audit on the 'Gateway_Primary' node. Look for "
                 'potential buffer overflows or undefined entities in the logs.',
  'initial_code': '/* Security Audit Log */',
  'hint': 'Trace TRX_8893 in the active system logs.',
  'duration': 60},
 {'id': 't3_uiux',
  'job_id': 'job_uiux',
  'level': 'Beginner',
  'number': 1,
  'title': 'Color Theory',
  'description': 'Which color combination provides the best contrast for text on a white '
                 'background?',
  'initial_code': None,
  'hint': 'Consider the accessibility guidelines (WCAG) for contrast ratios.',
  'duration': 10},
 {'id': 'uiux_t1',
  'job_id': 'job_uiux',
  'level': 'Beginner',
  'number': 1,
  'title': 'Accessibility Contrast Audit',
  'description': 'Perform a contrast ratio audit on the provided UI components. Identify elements '
                 'that fail WCAG 2.1 AA standards and suggest color corrections.',
  'initial_code': None,
  'hint': 'Look for light gray text on white backgrounds in the inspector.',
  'duration': 15},
 {'id': 'uiux_t2',
  'job_id': 'job_uiux',
  'level': 'Intermediate',
  'number': 2,
  'title': 'Mobile Portfolio Redesign',
  'description': 'Adapt the desktop portfolio layout for a mobile viewport. Ensure touch targets '
                 "are at least 44x44px and navigation is consolidated into a 'hamburger' menu.",
  'initial_code': None,
  'hint': 'Use the viewport toggle to see how elements stack vertically.',
  'duration': 40},
 {'id': 'uiux_t3',
  'job_id': 'job_uiux',
  'level': 'Professional',
  'number': 3,
  'title': 'Design System Architecture',
  'description': 'Architect a scalable design system using atomic design principles. Define the '
                 "'Atoms' and 'Molecules' for a complex enterprise dashboard.",
  'initial_code': None,
  'hint': 'Focus on reusable tokens for typography and spacing.',
  'duration': 60}]


def seed_database():
    models.Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        for job_data in SEED_JOBS:
            if not db.query(models.Job).filter(models.Job.id == job_data["id"]).first():
                db.add(models.Job(**job_data))
        db.commit()

        for task_data in SEED_TASKS:
            if not db.query(models.Task).filter(models.Task.id == task_data["id"]).first():
                db.add(models.Task(**task_data))
        db.commit()
    finally:
        db.close()


if __name__ == "__main__":
    seed_database()
    print(f"Seeded {len(SEED_JOBS)} jobs and {len(SEED_TASKS)} tasks (if missing).")
