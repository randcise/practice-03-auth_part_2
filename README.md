# CMS with RBAC (Role-Based Access Control)

## 📌 Project Description
This project implements a simple CMS (Content Management System) with Role-Based Access Control (RBAC).  
The system allows users to create, read, update, publish, and delete articles while enforcing strict access control rules based on user roles.

---

## 👥 User Roles

- **admin** — full access to all operations, including user management
- **editor** — can manage all articles but cannot manage users
- **author** — can create and manage only their own articles
- **reader** — can only read published articles

---

## 🔐 Core Features

### Articles
- Create articles
- Read published articles (accessible to all roles)
- Read all articles (admin, editor; author can read only their own drafts)
- Update articles (admin/editor — all articles; author — only their own)
- Publish articles (admin, editor only)
- Delete articles (admin — any; author — only their own drafts)

---

## 🛡 Security Features

### RBAC Middleware
- `authenticate` — verifies user authentication
- `authorize(permission)` — checks whether the user has required permissions

### IDOR Protection
- Ensures users can only access or modify their own resources where applicable

### Audit Logging
- Logs all unauthorized access attempts for security monitoring

---

## 🧪 Testing

The project includes tests written with **pytest**.

### Run tests:
```bash
pytest