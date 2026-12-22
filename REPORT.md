# Report, lab 26

**Name: Sobar Danil**
**Group: PO 25-Z**

## PR

- My `roles` PR: https://github.com/Danil-ai-sys/kilc-po25-z-backend-lab26-Danil-ai-sys/pull/1

## Who may do what

Check each line in `/docs` and write the status code you got: 200, 201, 204, 401 or 403.
"Someone else's item" means an item made by another user.

| Request | No token | user | admin |
|---|---|---|---|
| `GET` the item list | 200 | 200 | 200 |
| `POST` a new item | 401 | 201 | 201 |
| `PATCH` my own item | - | 200 | 200 |
| `PATCH` someone else's item | 401 | 403 | 403 |
| `DELETE` my own item | - | 204 | 204 |
| `DELETE` someone else's item | 401 | 403 | 204 |
| `GET /users` | 401 | 403 | 200 |
| `PATCH /users/{id}/role` | 401 | 403 | 200 |

## Check

`POST /users` with `"role": "admin"` in the body. What status did you get, and which line of your code gave it?

I got 422. It is the line `model_config = ConfigDict(extra="forbid")` in `UserIn` (`app/schemas.py`): a field that `UserIn` does not have makes the whole body invalid.

`boss` is logged in as admin. You run `python make_admin.py boss user`. `boss` calls `GET /users` again with the same token. What does `boss` get, and why? One sentence.

`boss` gets 403, because the role is not stored in the token: `get_current_user` reads the user row from the database on every request, so the new role `"user"` applies at once.

Why does the delete route check "owner or admin" itself, instead of using `AdminUser`? One sentence.

`AdminUser` only looks at who is calling, but "owner or admin" needs the lot itself (its `owner_id`), so the route must first find the lot and then compare.
