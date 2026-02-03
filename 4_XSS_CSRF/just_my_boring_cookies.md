# Challenge `Just my boring cookies` writeup

## Vulnerability
- The website is vulnerable to **Reflected Cross-Site Scripting (XSS)**.
- This occurs because the search bar takes user input and reflects it directly into the HTML response without any sanitization or encoding. When a user searches for a term, the page prints the input back into the DOM (searching for `%3Cscript%3E%3C%2Fscript%3E`, that is the URL encode version of `<script></script>` results in: `Found 0 articles with search query '%3Cscript%3E%3C%2Fscript%3E'`). Since the browser receives this value as part of the HTML, it immediately executes any injected script.
- This is a `reflected XSS` vulnerability, as the malicious payload is delivered via the request, the server reflects it back in the response, and the browser executes it, making the injected code only runs in the browser that initiated the request.

## Where
- The vulnerability lies in the blog post search feature, specifically in the search box and the search query parameter (`/?search=...`).
- The search term is inserted directly into the HTML response, allowing arbitrary script injection.

## Impact
- An attacker can execute arbitrary JavaScript within the victim's browser context.
- For example with a payload such as `<script>alert(document.cookie)</script>`, allows the attacker to access sensitive cookie values that are in the vitim's browser. In a real-world scenario, this could be used to steal session cookies, impersonate users, or perform actions on their behalf.

## NOTE
- However, the exploit does not compromise any server-side state, as it only exposes information already accessible to the client's browser. The attack is not persistent, meaning the injected script executes only for the user who loads the malicious request, so, if a user manually types the payload in their own browser, it affects only that browser.
- The flag obtained during exploitation was:
```
SSof{USERS_HAVE_NO_SECRETS}
```

## Steps to reproduce
1. Open a browser in private/incognito mode to ensure a clean session.

2. Navigate to the URL: `http://ssof2526.challenges.cwte.me:25251`

3. Insert the following XSS payload into the search bar:
```html
<script>alert(document.cookie)</script>
```

4. Click the Search button to submit the request and execute the reflected XSS. A pop-up will appear containing the cookie `SECRET="SSof{USERS_HAVE_NO_SECRETS}"` showing both the cookie name and its value.

5. Alternatively, the payload can be injected directly through the URL by placing the script in the query parameters and pressing Enter to submit:
```url
http://ssof2526.challenges.cwte.me:25251/?search=<script>alert(document.cookie)</script> 
```

5. (Optional) To verify, you can inspect the browser's developer tools to confirm that the cookie is named `SECRET`, and that contains the flag value.