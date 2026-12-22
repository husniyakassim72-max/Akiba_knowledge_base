\# Task 8: Django Debug Toolbar



\## 1. Introduction



Django Debug Toolbar is a development tool used to inspect and debug Django applications. It provides information about requests, database queries, execution time, and other application activities.



\## 2. Installation



Django Debug Toolbar was installed using:



`python -m pip install django-debug-toolbar`



Installed version: 9.0.0



\## 3. Configuration



The following configurations were added to the Django project:



\- Added `debug\_toolbar` to `INSTALLED\_APPS`.

\- Added `debug\_toolbar.middleware.DebugToolbarMiddleware` to `MIDDLEWARE`.

\- Added `INTERNAL\_IPS` with `127.0.0.1`.

\- Added the Debug Toolbar URL to the project's URL configuration:



`path('\_\_debug\_\_/', include('debug\_toolbar.urls'))`



\## 4. Testing



The Django development server was started successfully using:



`python manage.py runserver`



The Django admin page was opened locally, and the Debug Toolbar appeared on the right side of the browser.



The SQL panel was opened to inspect database queries.



\## 5. SQL Panel Results



The SQL panel displayed:



\- Database connection: default

\- Number of SQL queries: 3

\- Total SQL execution time: 17.84 ms



An SQL query was expanded to inspect the actual SQL statement executed by Django.



\## 6. Evidence



The following screenshot demonstrates the SQL panel and expanded SQL query:



\- `evidence/debug\_toolbar\_sql.png`



The query optimization screenshots from Task 7 are also available:



\- `evidence/unoptimized.png`

\- `evidence/optimized.png`



\## 7. Conclusion



Django Debug Toolbar was successfully installed and configured.



The toolbar helped inspect database queries and understand how Django communicates with the database. The SQL panel provided details about executed queries and their execution time.



This tool is useful for identifying unnecessary database queries and improving application performance.

