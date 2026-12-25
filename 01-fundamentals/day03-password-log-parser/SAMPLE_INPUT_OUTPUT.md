# Day 03 - Sample Input and Output

## Strong Password and Valid Log

Input:

```text
Strong@123
2026-12-22T10:30:00 ERROR Database unavailable
```

Output:

```text
Enter a password: Password strength: Strong
Enter a log line: Timestamp: 2026-12-22T10:30:00
Level: ERROR
Message: Database unavailable
```

## Weak Password and Invalid Log

Input:

```text
abc
invalid log
```

Output:

```text
Enter a password: Password strength: Weak
Missing: at least 8 characters, an uppercase letter, a digit, a special character
Enter a log line: Invalid log format. Use: timestamp LEVEL message
```
