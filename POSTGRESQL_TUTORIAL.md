# PostgreSQL: Install and Basic Usage

A short tutorial for installing PostgreSQL and using it from the command line.

---

## Installation

### macOS (Homebrew)

```bash
brew install postgresql@16
brew services start postgresql@16
```

To use the `psql` command, add to your PATH (e.g. in `~/.zshrc` or `~/.bashrc`):

```bash
export PATH="/opt/homebrew/opt/postgresql@16/bin:$PATH"
```

### Windows

1. Download the installer from [postgresql.org/download/windows](https://www.postgresql.org/download/windows/)
2. Run the installer and follow the setup wizard
3. Keep the default port (5432) and set a password for the `postgres` user
4. Add PostgreSQL to your PATH (the installer usually offers this)

### Linux (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
sudo systemctl start postgresql
```

---

## Quick Start

### 1. Connect to PostgreSQL

```bash
psql -U postgres
```

If you use a different user or no password, you may need:

```bash
psql -U postgres -h localhost
```

### 2. Create a Database

```bash
createdb dream_journal
```

Or from inside `psql`:

```sql
CREATE DATABASE dream_journal;
```

### 3. Connect to a Database

```bash
psql -U postgres -d dream_journal
```

### 4. Basic SQL Commands

| Command | Description |
|---------|-------------|
| `\l` | List all databases |
| `\c dbname` | Connect to database `dbname` |
| `\dt` | List tables in current database |
| `\d tablename` | Describe table structure |
| `\q` | Quit psql |

---

## Create a Table

```sql
CREATE TABLE dreams (
    id SERIAL PRIMARY KEY,
    content TEXT NOT NULL,
    interpretation TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

- `SERIAL` = auto-incrementing integer
- `PRIMARY KEY` = unique identifier for each row
- `TEXT` = variable-length text
- `TIMESTAMP` = date and time

---

## Insert Data

```sql
INSERT INTO dreams (content) VALUES ('I was flying over mountains');
INSERT INTO dreams (content, interpretation) 
VALUES ('A giant cat chased me', 'Symbolizes feeling overwhelmed by responsibilities');
```

---

## Query Data

```sql
-- Select all columns
SELECT * FROM dreams;

-- Select specific columns
SELECT id, content, created_at FROM dreams;

-- Filter with WHERE
SELECT * FROM dreams WHERE id = 1;

-- Order by date (newest first)
SELECT * FROM dreams ORDER BY created_at DESC;
```

---

## Update and Delete

```sql
-- Update a row
UPDATE dreams SET interpretation = 'New interpretation' WHERE id = 1;

-- Delete a row
DELETE FROM dreams WHERE id = 1;
```

---

## Connection String (for Python, Flask, etc.)

Format:

```
postgresql://username:password@host:port/database_name
```

Examples:

- Local, default user, no password: `postgresql://localhost/dream_journal`
- With user and password: `postgresql://myuser:mypass@localhost:5432/dream_journal`

---

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `psql: command not found` | Add PostgreSQL `bin` folder to your PATH |
| `connection refused` | Start PostgreSQL: `brew services start postgresql@16` (macOS) or `sudo systemctl start postgresql` (Linux) |
| `role "postgres" does not exist` | On macOS, your OS user may be the default; try `psql -d dream_journal` without `-U postgres` |
| `database does not exist` | Create it first: `createdb dream_journal` |
