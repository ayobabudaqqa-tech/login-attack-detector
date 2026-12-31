# Login Attack Detector

A small Python script that reads a login log and flags
suspicious IP addresses.

## What it detects
- **ALERT**: more than 2 failed logins from one IP
- **CRITICAL**: a successful login after more than 2 failures

## How to run
```
python detect.py
```

## Sample output
```
CRITICAL 10.0.0.5 OK after 3 fails
ALERT 10.0.0.5 3
OK 10.0.0.7 1
```

## Limitations
- The sample log is fake data made for practice
- No time window: old and new failures are counted together
- The threshold is fixed in the code

## What I learned
Log analysis, Python basics, and brute force detection.
