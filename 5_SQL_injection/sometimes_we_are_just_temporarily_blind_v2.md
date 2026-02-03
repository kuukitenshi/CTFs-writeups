# Challenge `Sometimes we are just temporarily blind-v2` writeup

## Vulnerability
- The website is vulnerable to a **Blind SQL Injection**.
- This occurs because the backend inserts user‑controlled input directly into SQL queries without any sanitization. 
- Even though the website does not display the results of the blog post search query, an attacker can still extract information by issuing true/false SQL conditions, and depending of the response, an attacker can observe differences, acting as a side‑channel allowing it to infer the database content without ever seeing it directly.

## Where
- The vulnerability occurs in the `Blog Posts search bar`, where the search parameter is concatenated into the SQL query without validation, affecting the endpoint `/search`, that is the one handling the blog post search logic.

## Impact
- This vulnerability allows attackers to `enumerate the database structure and extract sensitive information` using blind inference techniques. 
- Specifically, an attacker can discover table names, column names, and hidden or protected data, including the flag.

## NOTE
- No hints were needed for solving this challenge.
- The major change compared to the challenge [(Sometimes we are just temporarily blind)](sometimes_we_are_just_temporarily_blind.md) is that now, because we need queries to be case-sensitive, we can no longer use `LIKE`, instead, we must use the `==` operator to ensure exact, case-accurate comparisons.
- The flag obtained during exploitation was:
```
SSof{I_am_just_partially_blind_since_I_can_gEt_yoUr_datA_using_Boolean_Injections}
```

## Steps to reproduce
1. Open a browser and navigate to the URL: `http://ssof2526.challenges.cwte.me:25262`

2. Start by inserting a simple character such as `a` in the search field, in order to see the server's response:
```
Found 4 articles with search query 'a'
```
If we instead input `''` in the search the server will respond with:
```
(sqlite3.OperationalError) near "'%'": syntax error [SQL: SELECT id, title, content FROM blog_post WHERE title LIKE '%' '%' OR content LIKE '%' '%'] (Background on this error at: https://sqlalche.me/e/14/e3q8)
```
From where we can learn that the input is reflected unsanitized in the query and is likely part of an SQL `LIKE` search.
```
SELECT id, title, content 
FROM blog_post 
    WHERE title LIKE '%' '%' 
    OR content LIKE '%' '%'
```
After a few searches, we confirm that the website reports the 4 visible blog posts, even though their contents are never shown.

3. To enumerate table names, we rely on SQLite's internal table `sqlite_master`, injecting a `UNION` query and guess the table names one character at a time the payload:
```
' UNION SELECT tbl_name, type, NULL FROM 'sqlite_master' WHERE type='table' AND substr(tbl_name,1,{i}) == '{match}'; --
```
So, the final query will be something like:
```
SELECT id, title, content 
FROM blog_post 
    WHERE title LIKE '%' '%' 
    OR content LIKE '%' '%'
UNION 
SELECT tbl_name, type, NULL 
FROM sqlite_master 
    WHERE type='table' 
    AND substr(tbl_name,1,{i}) = '{match}'; -- 

```
Where `i` is the character index being tested, and `match` is the character being guessed from the charset ` :ABCDEFGHIJKLMNOPQRSTUVWXYZ_abcdefghijklmnopqrstuvwxyz{}` (`a–z`, `A–Z`, `_`, `{`, `}`, ` ` and `:`, ordered by increasing ASCII value).

Shortly, this payload extracts the substring of the first character of the name, converts it to ASCII, and checks whether it matches the guessed character. Now, because we need to consider case-sensitive options, we are using `==`, ensuring that uppercase and lowercase characters are distinguished correctly during enumeration, making it take much less time. If we were using `LIKE`, as it will treat uppercase and lowercase as equivalent, it will cause multiple candidates to match and make the enumeration considerably longer.

By iterating through all possible characters and concatenating positive matches, we progressively reconstruct each table name. This is equivalent to performing multiple queries like the one below, repeating the process until all table names are recovered:
```
' UNION SELECT tbl_name, type, NULL 
  FROM sqlite_master 
  WHERE type='table' 
    AND substr(tbl_name,1,1) == 'z'; --
```

4. Once we discover the table `super_s_sof_secrets`, we enumerate its column names using SQLite's `pragma_table_info` with the payload, and repeat the same character-by-character reconstruction process used for table names:
```
' UNION SELECT name, NULL, NULL FROM pragma_table_info('super_s_sof_secrets') WHERE substr(name,1,{i}) == '{match}'; --
```

5. Now we discovered the `secret` column inside the table, so to extract its value we can use the payload, and get the flag:
```
' UNION SELECT secret, NULL, NULL FROM 'super_s_sof_secrets' WHERE substr(secret,1,{i}) == '{match}'; --
```

5. To speed up the blind inference process, a Python script was created using multithreading, to automatically reconstruct table names, column names, and values.

It sends parallel requests to the `\?search=` endpoint with these payloads, to test multiple characters simultaneously.

We need to use the `==` operator to check exact matches when multiple results may be returned (e.g., when enumerating many table names), because in these cases, using `LIKE` would not work as it can match several possible values at once. Also, as case-sensitive extraction was needed, `SUBSTRING` was applied to isolate specific characters precisely.

When we are sure that only a single value will be returned, we can instead use `>=` comparisons to implement a binary-search extractor. This allows us to guess characters faster by splitting the charset and checking whether the target character is above or below the midpoint.

**NOTE:** The PoC script below automates this entire process and successfully retrieves the flag.

[(POC)](scripts/sometimes_we_are_just_temporarily_blind_v2.py)
