\# Students DB (PostgreSQL + Python)



\*\*Author:\*\* Hari Jeyaseelan  

\*\*Course:\*\* COMP 3005 – Database Management Systems  

\*\*Assignment:\*\* Database Interaction with PostgreSQL and Application Programming  

Implements the required CRUD operations for the `students` table using PostgreSQL and Python.



\## Database Schema

Table: `students`

\- `student\_id` INT, \*\*PRIMARY KEY\*\*, \*\*GENERATED ALWAYS AS IDENTITY\*\*

\- `first\_name` TEXT \*\*NOT NULL\*\*

\- `last\_name`  TEXT \*\*NOT NULL\*\*

\- `email`      TEXT \*\*NOT NULL UNIQUE\*\*

\- `enrollment\_date` DATE



\### Setup (pgAdmin)

1\. Create role `app\_user` (Login: Yes) and set a password.

2\. Create database `students\_db` with owner `app\_user`.

3\. Open \*\*Query Tool\*\* on `students\_db` and run:

&nbsp;  - `students\_schema.sql`

&nbsp;  - `students\_seed.sql`

4\. If needed, grant privileges:

&nbsp;  ```sql

&nbsp;  ALTER TABLE public.students OWNER TO app\_user;

&nbsp;  GRANT USAGE ON SCHEMA public TO app\_user;

&nbsp;  GRANT SELECT, INSERT, UPDATE, DELETE ON ALL TABLES IN SCHEMA public TO app\_user;

&nbsp;  GRANT USAGE, SELECT, UPDATE ON ALL SEQUENCES IN SCHEMA public TO app\_user;



