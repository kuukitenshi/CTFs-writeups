# Challenge `Money, money, money!` writeup

## Vulnerability
- The website is vulnerable to a **SQL Injection**, more specifically a **second-order SQL injection**.  
- This is because the injection can only be performed after a user is already registered in the system.  
- The injection is caused because the backend inserts user-controlled data (stored in the database) directly into SQL queries without sanitization.

## Where
- The vulnerability occurs in the `bio` field inside the user profile. Whatever the user writes in this field is later concatenated directly into an SQL `UPDATE` query without any validation or sanitization.

## Impact
- Allows users to manipulate database fields inside the `user` table.
- This allows an attacker to modify jackpot values.

## NOTE
- The flag obtained during exploitation was:
```
SSof{Can_you_UPDATE_your_tokens}
```

## Steps to reproduce
1. Open a browser and navigate to the URL: `http://ssof2526.challenges.cwte.me:25261`

2. Go to the Register user page and create a new account with a unique username (e.g., `user2`) and any password (e.g., `a`).

3. Log in using the newly created user.

4. Inside the user profile, begin testing for SQL injection by inserting a `'` in the `bio` field and clicking the `Update profile` button.

5. Then, an error will be triggered:
```
(sqlite3.OperationalError) near "user2": syntax error [SQL: UPDATE user SET bio = ''' WHERE username = 'user2'] (Background on this error at: https://sqlalche.me/e/14/e3q8)
```
From this, we can see that the backend performs an `UPDATE` query to set the value of the `bio` field:
```
UPDATE user 
SET bio = '''
    WHERE username = 'user2'
```
And we also know from the challenge [(I Will take care of this site)](i_will_take_care_of_this_site.md) that the `user` table contains the following columns:
```
user(id, username, password, bio, age, jackpot_val)
``` 

6. To exploit the vulnerability, insert the following payload into the ` bio` field:
``` 
', jackpot_val = '0
```
This transforms the SQL query into:
```
UPDATE user 
SET bio = '', jackpot_val='0' 
    WHERE username = 'user2'
```
The payload closes the `bio` value and injects a new assignment to `jackpot_val`, where we are setting its value to `0`, as we saw in the past challenge this corresponds to the jackpot.

7. After clicking `Update profile` button, the value is successfully updated, and the page will display the flag.

 