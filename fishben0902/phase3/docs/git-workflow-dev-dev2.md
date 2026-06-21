# Git Workflow and Conflict Resolution - dev / dev2

This file explains the Git workflow used for Phase 3.

## Branches Used

- main
- dev
- dev2

## Step 1 - Create dev branch

```bash
git checkout -b dev
```

Change `app.py`:

```python
return render_template("index.html", visits=visits, version="DEV")
```

Commit:

```bash
git add .
git commit -m "Changes from dev"
```

## Step 2 - Create dev2 branch

```bash
git checkout main
git checkout -b dev2
```

Change the same line in `app.py`:

```python
return render_template("index.html", visits=visits, version="DEV2")
```

Commit:

```bash
git add .
git commit -m "Changes from dev2"
```

## Step 3 - Merge dev into main

```bash
git checkout main
git merge dev
```

## Step 4 - Merge dev2 into main

```bash
git merge dev2
```

Git detects a conflict because both branches changed the same line.

Example conflict:

```python
<<<<<<< HEAD
return render_template("index.html", visits=visits, version="DEV")
=======
return render_template("index.html", visits=visits, version="DEV2")
>>>>>>> dev2
```

## Step 5 - Resolve the conflict

The final solution combines the two changes:

```python
return render_template(
    "index.html",
    visits=visits,
    version="DEV + DEV2"
)
```

Then commit the resolution:

```bash
git add app.py
git commit -m "Resolved merge conflict between dev and dev2"
```

## Explanation for the Lecturer

I created two branches, `dev` and `dev2`. Both branches changed the same line in `app.py`, so when I merged them into `main`, Git created a merge conflict. I resolved the conflict manually by combining the changes and committing the final result.
