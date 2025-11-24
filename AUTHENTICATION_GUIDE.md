# Authentication System User Guide

**Copyright (c) 2025 Grain Counter Research Application. All rights reserved.**

## Overview

The Grain Counter now includes a secure authentication system that allows administrators to manage user accounts and track who uses the application.

---

## 🔐 Features

- **Secure password storage** (SHA-256 hashing with salt)
- **Multi-user support** with role-based access (Admin / User)
- **Session management** and login tracking
- **Password change enforcement**
- **Admin tools** for user management
- **Activity logging** (last login timestamps)

---

## 🚀 Quick Start

### First Time Setup

1. **Start the Admin Tool:**
   ```bash
   python admin_tool.py
   ```

2. **Login with default credentials:**
   - Username: `admin`
   - Password: `admin123`

3. **Change the default password immediately!**
   - Select option 6: "Change my password"
   - Enter new secure password

### Using the Authenticated GUI

```bash
python grain_counter_gui_with_auth.py
```

- Login with your credentials
- The application tracks who counted which samples
- All results are tagged with your username

---

## 👤 User Roles

### Administrator
- Create new user accounts
- Reset user passwords
- Delete user accounts
- View all users
- All user permissions

### User
- Login to the application
- Count grains
- Save results
- Export data
- View own session history

---

## 🛠️ Administrator Guide

### Managing Users

#### 1. List All Users

```bash
python admin_tool.py
# Login → Select option 1
```

Shows:
- Username
- Full name
- Role (Admin/User)
- Status (Active/Disabled)

#### 2. Create New User

```bash
python admin_tool.py
# Login → Select option 2
```

Required information:
- **Username** (3+ characters, unique)
- **Full name**
- **Email address**
- **Role** (admin or user)
- **Password** (6+ characters)

Example:
```
Username: jsmith
Full name: John Smith
Email: john.smith@university.edu
Role: user
Password: ******
```

#### 3. Reset User Password

```bash
python admin_tool.py
# Login → Select option 3
```

- Enter username to reset
- Set new password
- User will be prompted to change password on next login

#### 4. Delete User

```bash
python admin_tool.py
# Login → Select option 4
```

**Warning:** This action cannot be undone!

- Cannot delete your own account
- Confirmation required

#### 5. View User Details

```bash
python admin_tool.py
# Login → Select option 5
```

Shows detailed information:
- Username and full name
- Email address
- Role and status
- Account creation date
- Last login timestamp

---

## 🔑 Password Management

### For Users

#### Change Your Password

Using the GUI:
1. Login to the application
2. You'll be prompted if password change is required
3. Follow instructions to change via admin tool

Using Admin Tool:
```bash
python admin_tool.py
# Login → Select option 6: "Change my password"
```

### For Administrators

#### Reset Another User's Password

```bash
python admin_tool.py
# Login → Select option 3: "Reset user password"
```

The user will be forced to change their password on next login.

---

## 🔒 Security Best Practices

### Password Requirements

- **Minimum length:** 6 characters
- **Recommended:** 12+ characters
- **Include:** Mix of uppercase, lowercase, numbers, symbols
- **Avoid:** Dictionary words, personal information, common patterns

### Account Security

1. **Change default admin password immediately**
2. **Use unique passwords** for each user
3. **Don't share credentials**
4. **Review user list regularly**
5. **Disable unused accounts**
6. **Monitor last login timestamps**

### Admin Responsibilities

- Create accounts only for authorized users
- Use strong passwords when creating accounts
- Inform users to change their password on first login
- Delete accounts when users leave
- Regularly audit user list

---

## 📋 User Workflows

### Research Lab Scenario

**Setup (Admin):**
```bash
python admin_tool.py
# Create accounts for lab members:
# - alice (researcher)
# - bob (researcher) 
# - carol (lab manager, admin)
```

**Daily Use (Users):**
```bash
python grain_counter_gui_with_auth.py
# Each researcher logs in with their credentials
# All measurements are tagged with their username
# Exports include user information
```

### Multi-Location Deployment

**Central Admin:**
- Creates accounts for each location
- Manages passwords centrally
- Reviews usage logs

**Location Users:**
- Login with their credentials
- Track grain counts
- Export data with user attribution

---

## 🗄️ User Data Storage

### Location

User credentials are stored in: `users.json`

**Important:** 
- Keep this file secure
- Back up regularly
- Don't share or commit to version control
- Passwords are hashed (not plaintext)

### Format

```json
{
    "username": {
        "password_hash": "...",
        "salt": "...",
        "role": "user",
        "full_name": "John Smith",
        "email": "john@example.com",
        "created": "2025-11-24T10:00:00",
        "last_login": "2025-11-24T14:30:00",
        "active": true,
        "must_change_password": false
    }
}
```

---

## 🔧 Command Reference

### Admin Tool

```bash
# Start admin tool
python admin_tool.py

# Login with admin credentials
Username: admin
Password: [your password]

# Main Menu Options:
1. List all users
2. Create new user
3. Reset user password
4. Delete user
5. View user details
6. Change my password
7. Logout and exit
```

### Authenticated GUI

```bash
# Start GUI with authentication
python grain_counter_gui_with_auth.py

# Login screen appears
Username: [your username]
Password: [your password]

# Use application normally
# All actions are logged to your account
```

### Test Authentication System

```bash
# Test the auth system
python auth_system.py

# Shows:
# - Default admin creation
# - Login test
# - Basic functionality
```

---

## 🆘 Troubleshooting

### "users.json not found"

**Solution:** The file is created automatically on first run with default admin account.

### "Too many failed login attempts"

**Solution:** Wait a moment and restart the admin tool. Maximum 3 attempts per session.

### "Only administrators can create users"

**Solution:** You must be logged in as an admin. Regular users cannot create accounts.

### "Username already exists"

**Solution:** Choose a different username. Usernames must be unique.

### "Cannot delete your own account"

**Solution:** Use another admin account to delete yours, or keep the account.

### "Must change password"

**Solution:** 
```bash
python admin_tool.py
# Login → Option 6: Change my password
```

### Forgot Admin Password

**Solution:** If you've lost all admin access:
1. Backup `users.json`
2. Delete `users.json`
3. Restart admin tool - creates new default admin
4. Recreate user accounts

---

## 📊 Export Data with User Info

### Results Include:

```csv
timestamp,user,image,auto_count,manual_additions,manual_removals,final_count
2025-11-24 14:30:00,jsmith,sample1.jpg,245,2,1,246
2025-11-24 14:35:00,jsmith,sample2.jpg,247,0,0,247
```

**Benefits:**
- Track who counted which samples
- Audit trail for research
- Accountability
- Quality control

---

## 🎓 Example Scenarios

### Scenario 1: New Lab Member

```bash
# Admin creates account
python admin_tool.py
# Option 2: Create new user
Username: newuser
Full name: New User
Email: newuser@lab.edu
Role: user
Password: [temporary password]

# Share credentials with new user
# User logs in first time
python grain_counter_gui_with_auth.py
# System prompts to change password
```

### Scenario 2: User Forgot Password

```bash
# Admin resets password
python admin_tool.py
# Option 3: Reset user password
Username: forgetful_user
New password: [temporary password]

# Inform user of new temporary password
# User changes it on next login
```

### Scenario 3: User Leaving Lab

```bash
# Admin disables/deletes account
python admin_tool.py
# Option 4: Delete user
Username: leaving_user
Confirm: yes

# Account and access removed
```

---

## 📖 Integration with Existing Tools

### Non-Authenticated Tools Still Work

You can still use:
- `grain_counter.py` (command line)
- `grain_counter_gui.py` (original GUI)
- `repeated_measurements.py`
- `batch_processor.py`

### Use Authenticated Version For:

- Multi-user environments
- Research labs
- Institutional deployments
- Quality control tracking
- Audit trail requirements

---

## 📝 License

Copyright (c) 2025 Grain Counter Research Application
Licensed under MIT License

See LICENSE file for full details.

---

## 🆘 Support

For authentication system issues:
1. Check this guide
2. Verify `users.json` permissions
3. Ensure Python can write to the directory
4. Check for file corruption (backup and recreate if needed)

For application support:
- See main README.md
- Check troubleshooting sections
- Contact your system administrator

---

**Last Updated:** November 2025  
**Version:** 1.1.0 with Authentication System

