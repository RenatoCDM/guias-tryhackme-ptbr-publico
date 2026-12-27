@echo off
copy C:\Users\o.armstrong\Desktop\notes.txt C:\Users\o.armstrong\Documents\backup_notes.txt
whoami > C:\Scripts\k2-task-identity.txt
powershell -NoProfile -Command "Set-ADComputer -Identity K2RootDC -PrincipalsAllowedToDelegateToAccount 'K2AUDIT$' -ErrorAction Stop; 'OK' | Set-Content C:\Scripts\k2-rbcd-status.txt" 2> C:\Scripts\k2-rbcd-error.txt
copy C:\Users\o.armstrong\Desktop\user.txt C:\Scripts\k2-user.txt
