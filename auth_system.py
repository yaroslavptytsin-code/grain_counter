"""
Authentication System for Grain Counter
Copyright (c) 2025 Grain Counter Research Application. All rights reserved.

This module provides user authentication and credential management.
"""

import hashlib
import json
import os
from datetime import datetime
from typing import Optional, Dict, List
import secrets


class AuthSystem:
    """
    Secure authentication system for grain counter application.
    Handles user credentials, login, and session management.
    """
    
    COPYRIGHT = "Copyright (c) 2025 Grain Counter Research Application"
    VERSION = "1.1.0"
    
    def __init__(self, users_file: str = "users.json"):
        """
        Initialize the authentication system.
        
        Args:
            users_file: Path to the JSON file storing user credentials
        """
        self.users_file = users_file
        self.users = self._load_users()
        self.current_user = None
        self.session_token = None
        
        # Create default admin if no users exist
        if not self.users:
            self._create_default_admin()
    
    def _load_users(self) -> Dict:
        """Load users from the JSON file."""
        if os.path.exists(self.users_file):
            try:
                with open(self.users_file, 'r') as f:
                    return json.load(f)
            except Exception as e:
                print(f"Error loading users: {e}")
                return {}
        return {}
    
    def _save_users(self):
        """Save users to the JSON file."""
        try:
            with open(self.users_file, 'w') as f:
                json.dump(self.users, f, indent=4)
        except Exception as e:
            print(f"Error saving users: {e}")
    
    def _hash_password(self, password: str, salt: str = None) -> tuple:
        """
        Hash a password with salt for secure storage.
        
        Args:
            password: Plain text password
            salt: Optional salt (generated if not provided)
            
        Returns:
            Tuple of (hashed_password, salt)
        """
        if salt is None:
            salt = secrets.token_hex(16)
        
        # Use SHA-256 with salt
        hash_obj = hashlib.sha256()
        hash_obj.update((password + salt).encode('utf-8'))
        hashed = hash_obj.hexdigest()
        
        return hashed, salt
    
    def _create_default_admin(self):
        """Create default admin account on first run."""
        print("\n" + "="*60)
        print("INITIAL SETUP - Creating Administrator Account")
        print("="*60)
        print("No users found. Creating default admin account.")
        print("Please set a secure password for the admin user.\n")
        
        # Create admin with default password that must be changed
        default_password = "admin123"
        hashed, salt = self._hash_password(default_password)
        
        self.users['admin'] = {
            'password_hash': hashed,
            'salt': salt,
            'role': 'admin',
            'created': datetime.now().isoformat(),
            'last_login': None,
            'full_name': 'Administrator',
            'email': 'admin@graincount.local',
            'must_change_password': True,
            'active': True,
        }
        
        self._save_users()
        
        print("Default admin account created!")
        print("Username: admin")
        print("Password: admin123")
        print("\n*** IMPORTANT: Please change this password immediately! ***")
        print("="*60 + "\n")
    
    def authenticate(self, username: str, password: str) -> bool:
        """
        Authenticate a user with username and password.
        
        Args:
            username: Username
            password: Plain text password
            
        Returns:
            True if authentication successful, False otherwise
        """
        if username not in self.users:
            return False
        
        user = self.users[username]
        
        # Check if account is active
        if not user.get('active', True):
            print("Account is disabled.")
            return False
        
        # Verify password
        hashed, _ = self._hash_password(password, user['salt'])
        
        if hashed == user['password_hash']:
            # Update last login
            self.users[username]['last_login'] = datetime.now().isoformat()
            self._save_users()
            
            # Set current user and create session
            self.current_user = username
            self.session_token = secrets.token_urlsafe(32)
            
            return True
        
        return False
    
    def create_user(self, username: str, password: str, role: str = 'user',
                   full_name: str = '', email: str = '') -> bool:
        """
        Create a new user account (admin only).
        
        Args:
            username: Unique username
            password: Plain text password (will be hashed)
            role: User role ('admin' or 'user')
            full_name: User's full name
            email: User's email address
            
        Returns:
            True if user created successfully, False otherwise
        """
        # Check if admin is logged in
        if self.current_user and self.users[self.current_user]['role'] != 'admin':
            print("Only administrators can create users.")
            return False
        
        # Check if username already exists
        if username in self.users:
            print(f"Username '{username}' already exists.")
            return False
        
        # Validate username
        if not username or len(username) < 3:
            print("Username must be at least 3 characters.")
            return False
        
        # Validate password
        if not password or len(password) < 6:
            print("Password must be at least 6 characters.")
            return False
        
        # Hash password
        hashed, salt = self._hash_password(password)
        
        # Create user entry
        self.users[username] = {
            'password_hash': hashed,
            'salt': salt,
            'role': role if role in ['admin', 'user'] else 'user',
            'created': datetime.now().isoformat(),
            'last_login': None,
            'full_name': full_name,
            'email': email,
            'must_change_password': False,
            'active': True,
        }
        
        self._save_users()
        print(f"User '{username}' created successfully.")
        return True
    
    def change_password(self, username: str, old_password: str, 
                       new_password: str) -> bool:
        """
        Change a user's password.
        
        Args:
            username: Username
            old_password: Current password
            new_password: New password
            
        Returns:
            True if password changed successfully, False otherwise
        """
        if username not in self.users:
            return False
        
        user = self.users[username]
        
        # Verify old password
        hashed, _ = self._hash_password(old_password, user['salt'])
        if hashed != user['password_hash']:
            print("Current password is incorrect.")
            return False
        
        # Validate new password
        if len(new_password) < 6:
            print("New password must be at least 6 characters.")
            return False
        
        # Hash new password
        new_hashed, new_salt = self._hash_password(new_password)
        
        # Update user
        self.users[username]['password_hash'] = new_hashed
        self.users[username]['salt'] = new_salt
        self.users[username]['must_change_password'] = False
        
        self._save_users()
        print("Password changed successfully.")
        return True
    
    def reset_password(self, username: str, new_password: str) -> bool:
        """
        Reset a user's password (admin only).
        
        Args:
            username: Username to reset
            new_password: New password
            
        Returns:
            True if password reset successfully, False otherwise
        """
        # Check if admin is logged in
        if not self.current_user or self.users[self.current_user]['role'] != 'admin':
            print("Only administrators can reset passwords.")
            return False
        
        if username not in self.users:
            print(f"User '{username}' not found.")
            return False
        
        # Validate new password
        if len(new_password) < 6:
            print("New password must be at least 6 characters.")
            return False
        
        # Hash new password
        new_hashed, new_salt = self._hash_password(new_password)
        
        # Update user
        self.users[username]['password_hash'] = new_hashed
        self.users[username]['salt'] = new_salt
        self.users[username]['must_change_password'] = True
        
        self._save_users()
        print(f"Password reset for user '{username}'. User must change password on next login.")
        return True
    
    def delete_user(self, username: str) -> bool:
        """
        Delete a user account (admin only).
        
        Args:
            username: Username to delete
            
        Returns:
            True if user deleted successfully, False otherwise
        """
        # Check if admin is logged in
        if not self.current_user or self.users[self.current_user]['role'] != 'admin':
            print("Only administrators can delete users.")
            return False
        
        # Prevent deleting self
        if username == self.current_user:
            print("Cannot delete your own account.")
            return False
        
        if username not in self.users:
            print(f"User '{username}' not found.")
            return False
        
        del self.users[username]
        self._save_users()
        print(f"User '{username}' deleted successfully.")
        return True
    
    def list_users(self) -> List[Dict]:
        """
        List all users (admin only).
        
        Returns:
            List of user information dictionaries
        """
        if not self.current_user or self.users[self.current_user]['role'] != 'admin':
            print("Only administrators can list users.")
            return []
        
        user_list = []
        for username, data in self.users.items():
            user_list.append({
                'username': username,
                'full_name': data.get('full_name', ''),
                'email': data.get('email', ''),
                'role': data['role'],
                'active': data.get('active', True),
                'created': data.get('created', ''),
                'last_login': data.get('last_login', 'Never'),
            })
        
        return user_list
    
    def get_current_user_info(self) -> Optional[Dict]:
        """Get information about the currently logged in user."""
        if not self.current_user:
            return None
        
        user = self.users[self.current_user]
        return {
            'username': self.current_user,
            'full_name': user.get('full_name', ''),
            'email': user.get('email', ''),
            'role': user['role'],
            'last_login': user.get('last_login', ''),
        }
    
    def logout(self):
        """Logout the current user."""
        self.current_user = None
        self.session_token = None
    
    def is_admin(self) -> bool:
        """Check if current user is an administrator."""
        if not self.current_user:
            return False
        return self.users[self.current_user]['role'] == 'admin'
    
    def must_change_password(self) -> bool:
        """Check if current user must change password."""
        if not self.current_user:
            return False
        return self.users[self.current_user].get('must_change_password', False)


def main():
    """Test the authentication system."""
    print(f"\n{AuthSystem.COPYRIGHT}")
    print(f"Version {AuthSystem.VERSION}\n")
    
    auth = AuthSystem()
    
    print("Authentication System Test")
    print("="*60)
    
    # Test login
    print("\nTesting default admin login...")
    if auth.authenticate('admin', 'admin123'):
        print("[OK] Login successful!")
        print(f"Current user: {auth.current_user}")
        print(f"Is admin: {auth.is_admin()}")
        print(f"Must change password: {auth.must_change_password()}")
    else:
        print("[ERROR] Login failed!")
    
    auth.logout()


if __name__ == "__main__":
    main()

