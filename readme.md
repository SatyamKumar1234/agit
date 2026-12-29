![agit logo](logo.png)
# AGIT
Basically i tried to make a git clone
***its pretty good***
***agit commands***
 
A small version control tool written in Python. It needs Python 3.12+ and does not need Git.
 
Run these from inside your project folder.
 
### init
Creates a `.agit` folder to hold your history.
 
```bash
python agit.py init
python agit.py init --path myproject
```
 
With `--path`, move into that folder before running other commands.
 
### commit
Saves a snapshot of all files, including those in subfolders.
 
```bash
python agit.py commit -m "your message"
```
 
### log
Lists all commits with their number, message, files, date and time.
![agit logo](log.png)
 
```bash
python agit.py log
```
 
### view
Copies a commit's files into a new `view_<number>` folder. Your working files are not touched.
 
```bash
python agit.py view 1
python agit.py view 1 --only a.txt b.py
python agit.py view 1 --exclude a.txt
```
 
### load
Restores a commit into your project folder. Asks for confirmation first.
 
```bash
python agit.py load 1
python agit.py load 1 --only a.txt
python agit.py load 1 --exclude a.txt
```
 
> **Warning:** `load` overwrites files. Commit your current work first. Files created after that commit are left in place.
 
### dlt
Deletes a commit from the history. Your working files are not touched.
 
```bash
python agit.py dlt 1
```
 
### Ignoring files
Add one file or folder name per line in `.agitignore.txt`. Lines starting with `#` are skipped.
 
```
# example
venv
__pycache__
secrets.txt
```
 
Names must match exactly. Wildcards such as `*.log` and paths such as `src/temp.txt` are not supported. `.agit`, `.git`, `.gitignore`, `.agitignore.txt` and `view_*` folders are always skipped.
### to do-
- [x] initialise 
- [x] commit
- [x] check logs
- [x] restore checkpoints
- [x] delete
- [ ] status diff branches
