# Report, lab 27

**Name: Sobar Danil**
**Group: PO 25-Z**

## PR

- My `refresh` PR: https://github.com/Danil-ai-sys/kilc-po25-z-backend-lab27-Danil-ai-sys/pull/1

## Tokens in /docs

Log in with `POST /auth/token` (the route itself, not the Authorize button: you need the answer). Call the refresh token from that answer R1. Then do the requests in this order and write the status code of each.

| # | Request | Status |
|---|---|---|
| 1 | `POST /auth/refresh` with R1. Call the new refresh token R2 | 200 |
| 2 | `POST /auth/refresh` with R1 again | 401 |
| 3 | `POST /auth/refresh` with R2 | 401 |
| 4 | `GET /users/me` with R1 as the token (Bruno: Auth, Bearer Token) | 401 |
| 5 | Log in again. `POST /auth/logout` with the new refresh token | 204 |
| 6 | `POST /auth/refresh` with the token from line 5 | 401 |

Why did line 3 fail, when R2 was never used? One sentence.

Using R1 a second time looked like a stolen copy, so the server marked every refresh token of this user as used, R2 included.

## Inside a token

Run this with your own refresh token in the quotes:

```bash
python -c "import jwt; print(jwt.decode('PASTE-TOKEN-HERE', options={'verify_signature': False}))"
```

What is inside: `sub` (the user name), `type` (`"refresh"`), `jti` (the id of the row in `refresh_tokens`) and `exp` (when it expires).

You did not give it `SECRET_KEY`, and it still worked. What must never go into a token? One sentence.

Passwords, `SECRET_KEY` and any other secret data must never go into a token, because it is only signed, not encrypted, and anyone can read it.

After logout, does the access token from line 5 still work for `GET /users/me` (check in Bruno)? Why? One sentence.

Yes (200): the server does not store access tokens and cannot close them, so it works until its `exp`, 15 minutes at most.
